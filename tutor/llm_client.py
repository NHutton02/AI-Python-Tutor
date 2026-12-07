import os
from time import perf_counter

from dotenv import load_dotenv
from openai import OpenAI

from tutor.prompts import SYSTEM_PROMPT


class LLMClient:
    """Manages communication with the OpenAI language model."""

    def __init__(self):
        load_dotenv()

        api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("OPENAI_MODEL", "gpt-5.4-mini")

        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is missing from .env")

        self.client = OpenAI(
            api_key=api_key,
            timeout=30.0,
            max_retries=1
        )

        self.history = []

    def send_message(self, user_input, module_prompt=""):
        """Send a student message and return the model's response."""

        messages = self.history + [
            {"role": "user", "content": user_input}
        ]

        start_time = perf_counter()

        response = self.client.responses.create(
            model=self.model,
            instructions=SYSTEM_PROMPT +"n\n" + module_prompt,
            input=messages,
            reasoning={"effort": "none"},
            max_output_tokens=1200,
            store=False
        )

        elapsed_time = perf_counter() - start_time

        answer = response.output_text

        if response.status != "completed" or not answer.strip():
            raise RuntimeError(
                "The model did not return a complete response."
            )

        # Update history only after a successful response
        self.history = messages + [
            {"role": "assistant", "content": answer}
        ]

        usage = response.usage

        return {
            "answer": answer,
            "model": response.model,
            "input_tokens": usage.input_tokens if usage else None,
            "output_tokens": usage.output_tokens if usage else None,
            "total_tokens": usage.total_tokens if usage else None,
            "response_time": elapsed_time
        }

    def reset_history(self):
        """Clear the current conversation."""
        self.history.clear()

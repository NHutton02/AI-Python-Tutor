"""Streamlit interface for the COSC 461 AI Python Tutor."""

import streamlit as st
from openai import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    RateLimitError,
)

from tutor.llm_client import LLMClient
from tutor.modules import Tutor, MODE_LABELS
from tutor.metrics import log_interaction


st.set_page_config(
    page_title="AI Python Tutor",
    page_icon="🐍",
    layout="wide",
)


def display_metrics(result):
    """Display API usage for a single successful response."""
    cost = result["estimated_cost"]
    cost_text = f"${cost:.6f}" if cost is not None else "Unavailable"

    with st.expander("Performance metrics"):
        cols = st.columns(3)
        cols[0].metric("Input tokens", result["input_tokens"] if result["input_tokens"] is not None else "N/A")
        cols[1].metric("Output tokens", result["output_tokens"] if result["output_tokens"] is not None else "N/A")
        cols[2].metric("Total tokens", result["total_tokens"] if result["total_tokens"] is not None else "N/A")

        cols = st.columns(3)
        cols[0].metric("Cached input", result["cached_input_tokens"])
        cols[1].metric("Estimated cost", cost_text)
        cols[2].metric("API latency", f"{result['response_time']:.2f}s")
        st.caption(f"Model: {result['model']}")


def display_sidebar():
    """Choose a mode and display successful session usage."""
    with st.sidebar:
        st.header("Tutor settings")
        mode = st.selectbox(
            "Tutoring mode",
            options=["auto", *MODE_LABELS.keys()],
            format_func=lambda value: (
                "Automatic" if value == "auto" else MODE_LABELS[value]
            ),
            help="Automatic selects a module based on your question.",
        )

        if st.button("Reset conversation"):
            st.session_state.tutor.reset()
            st.session_state.messages = []
            st.session_state.results = []
            st.session_state.log_warning = False
            st.rerun()

        st.divider()
        st.subheader("Session statistics")
        results = st.session_state.results

        st.metric("Successful interactions", len(results))

        tokens = [r["total_tokens"] for r in results]
        costs = [r["estimated_cost"] for r in results]
        st.metric(
            "Total tokens",
            f"{sum(tokens):,}" if all(v is not None for v in tokens) else "Unavailable",
        )
        st.metric(
            "Estimated session cost",
            f"${sum(costs):.6f}" if all(v is not None for v in costs) else "Unavailable",
        )
        avg_time = (
            sum(r["response_time"] for r in results) / len(results)
            if results else 0.0
        )
        st.metric("Average API latency", f"{avg_time:.2f}s")

        st.caption("Session totals include successful responses only. Reset clears the session, not the CSV log or API charges.")
        st.divider()
        st.caption(f"Active model: {st.session_state.tutor.llm_client.model}")
        st.caption("AI-generated explanations may contain mistakes. Student code is not executed.")

    return None if mode == "auto" else mode


def display_message(message):
    """Render an existing conversation entry."""
    with st.chat_message(message["role"]):
        if message["role"] == "assistant":
            result = message["result"]
            st.caption(result["module"])
            st.markdown(result["answer"])
            display_metrics(result)
        else:
            # Keep submitted code and indentation visible.
            st.text(message["content"])


def main():
    st.title("AI Python Tutor")
    st.caption("COSC 461 | Learn, practice, debug and improve your Python skills.")

    if "tutor" not in st.session_state:
        try:
            st.session_state.tutor = Tutor(LLMClient())
        except RuntimeError:
            st.error("Configuration error. Check your local .env file.")
            st.stop()

    if "messages" not in st.session_state:
        st.session_state.messages = []
        st.session_state.results = []
        st.session_state.log_warning = False

    selected_mode = display_sidebar()

    if st.session_state.log_warning:
        st.warning("A previous response could not be saved to the performance log.")

    if not st.session_state.messages:
        st.info(
            "Ask a Python question, request an example, paste code for debugging, "
            "generate an exercise, or submit a solution for feedback."
        )
        st.markdown(
            "**Try asking:**\n"
            "- Explain what a Python list is.\n"
            "- Show me an example of a for loop.\n"
            "- Give me a practice exercise about functions."
        )

    for message in st.session_state.messages:
        display_message(message)

    prompt = st.chat_input("Ask a Python question or paste your code...")

    if prompt is not None:
        if not prompt.strip():
            st.warning("Please enter a question or code.")
            return

        with st.chat_message("user"):
            st.text(prompt)

        try:
            with st.spinner("Tutor is generating a response..."):
                result = st.session_state.tutor.respond(
                    prompt, selected_mode=selected_mode
                )
        except AuthenticationError:
            st.error("Authentication failed. Check your API key.")
            return
        except RateLimitError:
            st.error("API rate limit or quota exceeded. Check your usage or billing.")
            return
        except APIConnectionError:
            st.error("Unable to connect to OpenAI. Check your network and try again.")
            return
        except APIStatusError as error:
            st.error(f"API request failed: HTTP {error.status_code}.")
            return
        except (RuntimeError, ValueError):
            st.error("The tutor could not complete this request. Please try again.")
            return

        st.session_state.messages.extend([
            {"role": "user", "content": prompt},
            {"role": "assistant", "result": result},
        ])
        st.session_state.results.append(result)

        try:
            log_interaction(result)
        except OSError:
            st.session_state.log_warning = True

        # Refresh sidebar totals and render the new conversation.
        # The submitted chat input is not sent again on this rerun.
        st.rerun()


if __name__ == "__main__":
    main()

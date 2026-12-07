import os
from time import perf_counter

from dotenv import load_dotenv
from openai import OpenAI

# Load configuration from the .env file
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL", "gpt-5.4-mini")

# Verify that an API key is configured
if not api_key:
    raise RuntimeError("OPENAI_API_KEY is missing from .env")

# Initialize the OpenAI client
client = OpenAI(api_key=api_key)

print("Testing OpenAI API connection...")
print(f"Selected model: {model}")

# Record the request start time
start_time = perf_counter()

# Send a test request to the model
response = client.responses.create(
    model=model,
    instructions="You are a beginner-friendly Python tutor.",
    input="Explain what a Python variable is in three sentences.",
    reasoning={"effort": "none"},
    max_output_tokens=300,
    store=False
)

# Calculate response time
elapsed_time = perf_counter() - start_time

# Display the generated response
print("\nAI Response:")
print(response.output_text)

# Display token usage
print("\nToken Usage:")
print(f"Input tokens: {response.usage.input_tokens}")
print(f"Output tokens: {response.usage.output_tokens}")
print(f"Total tokens: {response.usage.total_tokens}")

print(f"\nResponse time: {elapsed_time:.2f} seconds")

print("\nAPI connection successful!")

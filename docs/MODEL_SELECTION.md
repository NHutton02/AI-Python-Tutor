# LLM Model Selection

## 1. Selected Model

- Provider: OpenAI
- Model: GPT-5.4 mini
- Model identifier: gpt-5.4-mini
- Integration method: OpenAI Responses API
- Programming language: Python
- Context window: 400,000 tokens
- Reasoning effort: None (initial configuration)

## 2. Selection Rationale

GPT-5.4 mini was selected because it provides a balance
between coding capabilities, response quality, computational
efficiency, and operational cost.

The model is expected to support all five core tutoring
modules without requiring additional model training or
specialized local hardware.

Using a hosted API also allows development to focus on
prompt engineering, tutoring functionality, user interaction,
and system evaluation.

## 3. Alternatives Considered

### GPT-5 mini

A lower-cost hosted model that could also support introductory
Python tutoring.

### Locally Hosted LLM

Open-weight models such as Qwen were considered for local
deployment through Ollama. This approach would eliminate API
fees but introduce additional hardware requirements and
model configuration.

The hosted API approach was selected to reduce implementation
complexity and follow the project handout's recommendation.

## 4. Integration Strategy

The application will communicate with the model using the
OpenAI Python SDK and Responses API.

System instructions will establish the tutor's educational
behavior, while student input will determine the requested
tutoring assistance.

Model communication will eventually be isolated within
tutor/llm_client.py.

## 5. Credential Management

API credentials are stored locally in a private .env file
and loaded using python-dotenv.

The .env file is excluded from version control through
.gitignore. A .env.example file provides a configuration
template without exposing sensitive credentials.

## 6. Tokenization

Tokenization converts text into smaller units called tokens
that are processed by the language model.

The application will demonstrate tokenization using tiktoken
with a compatible encoding and record actual token usage
returned by the API.

The following metrics will be collected:

- Input tokens
- Cached input tokens
- Output tokens
- Total tokens
- Estimated request cost
- Response time

## 7. Cost Analysis

Standard API pricing as of December 6, 2026:

- Uncached input: $0.75 per million tokens
- Cached input: $0.075 per million tokens
- Output: $4.50 per million tokens

Estimated request cost:

Cost = ((Uncached Input Tokens * 0.75)
      + (Cached Input Tokens * 0.075)
      + (Output Tokens * 4.50)) / 1,000,000

The initial project budget is $5.

Actual costs will be estimated using token usage recorded
during development and evaluation.

## 8. Initial Connection Test

- Test file: check_api.py
- Connection status: Successful
- Model: GPT-5.4 mini
- Test prompt: Explain what a Python variable is in three sentences.

### Recorded Results

- Input tokens: TBD
- Output tokens: TBD
- Total tokens: TBD
- Response time: TBD

The successful connection establishes that the application
can communicate with the selected language model.

## 9. Model Limitations

- Generated responses may contain incorrect information.
- An internet connection is required.
- API requests incur usage-based costs.
- Response latency may vary.
- Model outputs may vary between identical requests.
- Student code is not automatically executed or verified.
- Educational usefulness must be evaluated through testing.

## 10. References

OpenAI GPT-5.4 mini Documentation:
https://developers.openai.com/api/docs/models/gpt-5.4-mini

OpenAI Responses API:
https://developers.openai.com/api/reference/responses/overview

OpenAI Token Counting:
https://developers.openai.com/api/docs/guides/token-counting

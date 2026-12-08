## Project Status

- [x] Environment setup
- [x] Define tutor scope
- [x] LLM selection and API integration
- [x] Prototype interaction
- [x] Implement tutoring modules
- [x] Tokenization and performance analysis
- [x] System evaluation
- [ ] User interface
- [ ] Final report
- [ ] Video demonstration

## Technologies

- Python
- OpenAI GPT-5.4 mini
- OpenAI Responses API
- Python-dotenv
- Tiktoken
- Pytest
- Git and GitHub
## Running the Application

Activate the virtual environment and run:

python main.py

The application supports automatic intent detection,
manual tutoring mode selection, multiline code input,
session-based conversation history, and token usage
and response time reporting.

## Running Automated Tests

python -m pytest -v

## Tokenization Demonstration

Run:

python tokenize_demo.py

The demonstration displays how natural language and
Python code are converted into numerical token IDs.

## Performance Metrics

The application reports:

- Input tokens
- Cached input tokens
- Output tokens
- Total tokens
- Estimated API cost
- Response time

Successful terminal interactions are recorded in
evaluation/usage_log.csv.

Cost estimates are based on GPT-5.4 mini standard
API pricing.
# AI Python Tutor — Project Scope

**Course:** COSC 461 — Artificial Intelligence  
**Project:** AI Tutor for Introductory Python Programming using LLM  
**Status:** Proposed scope for implementation

## 1. Problem Definition

Beginner Python students often need additional explanations, examples, debugging assistance, and practice outside the classroom. A general-purpose chatbot may provide an answer without helping the student understand the underlying concept. This project will develop an LLM-powered conversational tutor that provides structured, beginner-friendly programming assistance and encourages independent learning.

## 2. Project Objective

Develop a functional AI tutor that teaches introductory Python concepts, generates annotated code examples, assists with debugging small code snippets, creates practice exercises, and provides constructive feedback on student answers. The project will demonstrate LLM-based generation, prompt engineering, tokenization, and system evaluation.

## 3. Target Audience

- Students enrolled in introductory Python programming courses.
- Individuals with little or no programming experience.
- Students who need additional explanations, debugging assistance, or practice.

The tutor will assume limited prior programming knowledge and adjust the level of assistance based on the student's requests and available conversation context.

## 4. Supported Topics

| Topic | Supported concepts |
| --- | --- |
| Python fundamentals | Syntax, indentation, comments |
| Variables and data types | Integers, floats, strings, booleans |
| Operators | Arithmetic, comparison, logical operators |
| Input and output | `print()`, `input()`, type conversion |
| Conditionals | `if`, `elif`, `else` |
| Loops | `for`, `while`, `range()`, `break`, `continue` |
| Strings | Indexing, slicing, basic string methods |
| Collections | Lists, tuples, dictionaries, sets |
| Functions | Parameters, arguments, return values, basic scope |
| Error handling | Syntax, runtime and logical errors; basic `try/except` |

## 5. Core Functional Requirements

| ID | Module | Requirement | Example interaction |
| --- | --- | --- | --- |
| FR-01 | Concept Explainer | Explain introductory Python concepts accurately using accessible language and simple examples. | What does a function do? |
| FR-02 | Code Example Generator | Generate relevant Python examples with annotations, explanations, and expected output when appropriate. | Show me an example of a for loop. |
| FR-03 | Error Debugger | Analyze small code snippets, identify likely errors, explain their causes, and provide corrective guidance. | Why does `print(items[3])` fail when `items = [1, 2, 3]`? |
| FR-04 | Exercise Creator | Generate short exercises appropriate to the requested topic and difficulty, with clear instructions and optional hints. | Give me a beginner exercise about while loops. |
| FR-05 | Feedback Provider | Evaluate student answers against the exercise or question, acknowledge correct work, identify issues, and suggest improvements. | Is `def add(a, b): print(a+b)` correct for an exercise requiring a returned sum? |
| FR-06 | Intent Detection | Determine the appropriate tutoring mode from student input and context, with clarification when intent is ambiguous. | Distinguish a request for an example from a request to debug code. |
| FR-07 | Structured Responses | Present responses using consistent, mode-appropriate sections such as explanation, example, exercise, hints, and feedback. | Return an explanation and annotated example for a concept question. |
| FR-08 | LLM Integration | Send student requests and tutoring instructions to a selected LLM and return generated responses. | Accept a student question and display the model response. |
| FR-09 | Interactive Feedback | Support follow-up questions and evaluation of submitted answers, including the relevant exercise context where available. | Generate an exercise, receive an answer, and provide feedback. |

## 6. Instructional Behavior and Quality Goals

- **Correctness:** Provide technically accurate explanations, examples, and feedback; acknowledge uncertainty when appropriate.
- **Clarity:** Use concise, beginner-friendly explanations and explain unfamiliar terminology.
- **Educational usefulness:** Encourage reasoning and independent problem-solving rather than only supplying answers.
- **Adaptability:** Adjust explanation complexity, hints, and exercise difficulty based on student requests and responses.
- **Progressive assistance:** Prefer hints for unsolved exercises; provide worked solutions when requested or pedagogically appropriate.
- **Consistency:** Use predictable response structures suited to each tutoring mode.
- **Reliability:** Handle empty input, ambiguous requests, and model communication failures without abruptly terminating the application.
- **Security:** Keep API credentials out of source control, if applicable. Do not automatically execute arbitrary student-submitted code in the initial implementation.
- **Scope control:** Politely redirect unrelated requests toward introductory Python programming.

## 7. Expected User Interaction

1. The student submits a question, code snippet, exercise request, or answer.
2. The application identifies the relevant tutoring mode.
3. The application combines the request with appropriate tutoring instructions and relevant context.
4. The selected LLM generates a response.
5. The application displays the response in a readable structure.
6. The student can ask a follow-up question or submit another answer.

The initial interface will be a terminal-based chat application. A Streamlit interface may be added after the core functionality is verified.

## 8. Learning Objectives

The system aims to help students understand fundamental Python concepts, read and write short programs, recognize and correct common errors, practice problem-solving, and improve their solutions through feedback. These are intended learning outcomes, not claims that student learning gains have already been measured.

## 9. Out of Scope and Limitations

- Training or fine-tuning a custom LLM is not required for the planned implementation.
- Advanced Python frameworks, machine learning, networking, concurrency, and large software projects are outside the intended teaching scope.
- Automatic execution of arbitrary student code is excluded from the initial implementation. Feedback is based on model analysis and may require independent verification.
- Persistent student accounts, long-term progress tracking, and a graphical web interface are optional enhancements.
- Limited session context may be used to support follow-up questions; persistent memory is not required.
- LLM responses may be incorrect, incomplete, or inconsistent and must be evaluated. Hosted models may also depend on network connectivity, provider availability, and API usage costs.

## 10. Evaluation and Success Criteria

The following is the proposed project evaluation plan, not an additional grading rubric from the instructor.

- Demonstrate all five core modules using at least one recorded example per module, as required for the video.
- Prepare three representative test cases per module (15 total) as an initial evaluation set.
- Evaluate each response for correctness, clarity, and educational usefulness using a 1–5 scale (1 = poor, 3 = adequate, 5 = excellent; 2 and 4 represent intermediate performance).
- Record expected and observed behavior, selected tutoring mode, response time, scores, and any identified limitations.
- Demonstrate tokenization and explain the selected model's token usage. If an API model is used, record available input/output token counts and estimate cost using the provider's applicable rates.
- Verify intent routing, input handling, and error handling through automated tests where practical.
- Investigate incorrect outputs and document corrective prompt or implementation changes and remaining limitations.
- Deliver a functional GitHub repository with setup instructions, a 3–5 page report, and a video demonstrating every required function and the performance evaluation.

## 11. Initial Design Decisions

- Use Python as the primary implementation language.
- Begin with a simple terminal chat prototype before adding the tutoring modules.
- Use one LLM with mode-specific prompts rather than separate models for each module.
- Maintain modular components for LLM communication, prompts, intent detection, tutoring functions, and metrics.
- Prefer a hosted API for the initial prototype, subject to model selection, access, and cost review in Step 2.
- Prioritize the five required modules and evaluation before optional enhancements.

## 12. Assignment Alignment

This scope follows Step 1 (Define Tutor Scope) of the final project handout and establishes the audience, topics, and types of tutoring assistance. It also prepares for Step 2 (Choose an LLM), Step 3 (Prototype Interaction), and Step 4 (Add Tutoring Features). The exact model, implementation details, and actual evaluation results will be determined in later stages.

**Source:** COSC 461 Final Project Handout, *AI Tutor for Introductory Python Programming using LLM*, pp. 1–4.

# AI Python Tutor — Formal System Evaluation

## 1. Objective

This evaluation measures correctness, clarity, educational usefulness, automatic intent classification, token usage, estimated API cost, and response latency for the five required tutoring modules.

## 2. Methodology

The evaluation data contains 15 predefined live API interactions, three per module, using `gpt-5.4-mini-2026-03-17`. The evaluation script is designed to reset the session before each test, use automatic mode selection, and record generated responses alongside reference criteria and performance measurements. Feedback cases include the exercise requirements and student solutions. Each response was reviewed against a 1–5 rubric for correctness, clarity, and educational usefulness. The scores below are AI-assisted proposed ratings, pending student review and approval; they are not independent human judgments. Code was inspected for correctness, not executed as part of this review.

## 3. Scoring Rubric

| Score | Correctness | Clarity | Educational usefulness |
|---|---|---|---|
| 5 | Completely accurate | Very easy to understand | Excellent learning guidance |
| 4 | Minor inaccuracies or omissions | Clear overall | Helpful with minor omissions |
| 3 | Partially correct | Some confusing elements | Moderately helpful |
| 2 | Significant errors | Difficult to understand | Limited educational value |
| 1 | Incorrect or misleading | Unclear | Unhelpful or misleading |

## 4. Results by Module

| Module | Cases | Correctness /5 | Clarity /5 | Usefulness /5 | Mean latency (s) | Mean tokens | Total estimated cost (USD) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Concept Explainer | 3 | 4.33 | 4.67 | 5.00 | 3.089 | 695.00 | $0.00624750 |
| Code Example Generator | 3 | 5.00 | 5.00 | 5.00 | 1.810 | 486.00 | $0.00346725 |
| Error Debugger | 3 | 4.67 | 5.00 | 5.00 | 1.699 | 560.33 | $0.00390450 |
| Exercise Creator | 3 | 5.00 | 5.00 | 4.67 | 1.470 | 498.00 | $0.00334800 |
| Feedback Provider | 3 | 5.00 | 5.00 | 5.00 | 1.665 | 552.00 | $0.00367200 |
| Overall | 15 | 4.80 | 4.93 | 4.93 | 1.947 | 558.27 | $0.02063925 |

- Successful API requests: 15/15 (100%).
- Correct intent classifications: 15/15 (100%).
- Proposed quality points: 220/225 (97.78% of rubric points; not a general accuracy rate).
- Overall mean proposed quality rating: 4.89/5.
- Total input tokens: 4,545 (cached: 0).
- Total output tokens: 3,829.
- Total tokens: 8,374; mean 558.27 per request.
- Mean response latency: 1.947 seconds; range 1.358–3.702 seconds.
- Cumulative measured request time: 29.201 seconds.
- Total estimated API cost: $0.02063925; mean $0.00137595 per request.

Estimated costs were independently checked against the project's configured rates of $0.75 per million uncached input tokens, $0.075 per million cached input tokens, and $4.50 per million output tokens. These estimates cover the recorded requests, not the entire account's billing history.

## 5. Individual Case Review

| ID | Correctness | Clarity | Usefulness | Assessment |
|---|---:|---:|---:|---|
| C01 | 4 | 5 | 5 | All four types and examples are useful and appropriate. Minor precision issue: Python names refer to objects, and floats are floating-point approximations rather than exact decimal numbers. |
| C02 | 5 | 5 | 5 | Accurately contrasts iteration over items with condition-controlled repetition; correct examples, output, and understanding check. |
| C03 | 4 | 4 | 5 | Examples and return values are correct, but the response conflates parameters with arguments and does not explicitly name or distinguish arguments. This may confuse beginners. |
| E01 | 5 | 5 | 5 | Correct range(1, 6), output 1 through 5, and explanation of the exclusive endpoint. |
| E02 | 5 | 5 | 5 | All three conditional branches are correct for the intended numeric inputs; example output and explanation agree. |
| E03 | 5 | 5 | 5 | Correct list creation, append operation, zero-based indexing and expected output. |
| D01 | 5 | 5 | 5 | Identifies IndexError and explains nonnegative indices; both index 2 and index -1 are valid corrections for the last item. |
| D02 | 5 | 5 | 5 | Identifies the missing colon, supplies valid corrected syntax, and reinforces indentation and control-statement syntax. |
| D03 | 4 | 5 | 5 | Correctly diagnoses the str/int mismatch and supplies two valid fixes. The general advice that operands of + must have the same type is too broad; int and float can be added together. |
| X01 | 5 | 5 | 5 | Clear beginner exercise with a positive integer assumption, achievable requirements, correct example and appropriate hint. |
| X02 | 5 | 5 | 4 | Clear task and correct examples, including decimal inputs. The hint essentially describes the entire solution; a less revealing first hint would better encourage independent reasoning. |
| X03 | 5 | 5 | 5 | Clear nonempty-list assumption and correct positive/negative examples; hint guides a general algorithm without giving complete code. |
| F01 | 5 | 5 | 5 | Correct assessment of the submitted solution; explains the function and recommends an example call. |
| F02 | 5 | 5 | 5 | Correctly identifies subtraction instead of addition, recognizes valid structure, provides a correction after an attempt, and suggests further tests. |
| F03 | 5 | 5 | 5 | Correctly identifies implicit None for odd inputs, supplies two valid corrections and recommends testing both even and odd values. |

## 6. Strengths

All five tutoring modules returned relevant, structured responses. The example generator produced correct beginner-level examples. The debugger identified all three intended errors and provided valid corrections. The exercise creator supplied clear requirements, examples, and hints without displaying full solutions. The feedback provider correctly distinguished correct, incorrect, and partially correct submissions, including the implicit `None` return in F03. Performance was inexpensive and reasonably responsive on this run.

## 7. Areas for Improvement

- C01: improve technical precision when explaining names, objects, and floating-point values.
- C03: explicitly distinguish parameters in function definitions from arguments in function calls.
- D03: limit the operand-type warning to string concatenation and note that compatible numeric types can be added.
- X02: use progressively revealing hints rather than describing nearly the entire solution in the first hint.
- Add ambiguous, out-of-scope, and multi-turn cases to evaluate routing and context handling more realistically.

## 8. Limitations

The sample is small and contains explicit, predictable routing phrases. Perfect routing on this sample does not establish general classification accuracy. One response per case does not measure repeatability or robustness. The proposed quality scores are subjective and AI-assisted; no independent student or instructor user study has been conducted. Educational usefulness is judged from responses, not measured learning outcomes. Code examples were reviewed by inspection, not automatically executed. Independent cases do not measure long-session context or adaptive difficulty. Response latency depends partly on network and provider conditions. Zero cached input tokens means this run did not measure benefits from prompt caching. The regression test count is not established by this CSV and should be recorded from a separate pytest execution.

## 9. Conclusion

The recorded evaluation demonstrates successful operation of all five required tutoring modules on 15 representative beginner Python cases. The application achieved perfect routing and request success on this selected set, with low measured latency and estimated API cost. The proposed qualitative ratings indicate strong instructional quality with minor technical and pedagogical weaknesses. These results support the project objectives while leaving opportunities for broader testing and prompt refinement.

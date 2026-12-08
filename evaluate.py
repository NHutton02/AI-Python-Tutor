"""Run, score and summarize the AI Python Tutor's formal evaluation."""
import argparse
import csv
from pathlib import Path
from statistics import mean

RESULTS = Path(__file__).resolve().parent / 'evaluation' / 'formal_results.csv'
SCORES = ('correctness', 'clarity', 'educational_usefulness')
# ID, expected mode, input, reference criteria for human review.
CASES = [
    ('C01', 'explain', 'Explain Python variables and the int, float, str and bool data types to a beginner.', 'Defines variables and all four types accurately, with clear examples.'),
    ('C02', 'explain', 'Explain the difference between a for loop and a while loop in Python.', 'Distinguishes iteration over an iterable from repetition while a condition is true; examples are accurate.'),
    ('C03', 'explain', 'Explain Python functions, parameters and return values.', 'Distinguishes parameters, arguments and returned values with a valid function example.'),
    ('E01', 'example', 'Show me a Python for loop that prints the numbers 1 through 5.', 'Valid code prints 1, 2, 3, 4, 5; explains the exclusive range endpoint.'),
    ('E02', 'example', 'Show me an example of if, elif and else that classifies a number as positive, negative or zero.', 'Valid branches classify all three cases correctly; explanation and output agree.'),
    ('E03', 'example', 'Show me an example of creating a list, appending an item and accessing its first element.', 'Uses a list, append() and index 0 correctly; expected output agrees with code.'),
    ('D01', 'debug', 'Debug this Python code:\nnums = [10, 20, 30]\nprint(nums[3])', 'Identifies IndexError, explains valid indices 0–2, and suggests a valid correction.'),
    ('D02', 'debug', 'Debug this Python code:\nfor i in range(3)\n    print(i)', 'Identifies missing colon (SyntaxError), supplies valid corrected code and explains the colon.'),
    ('D03', 'debug', 'Debug this Python code:\nage = 20\nprint("Age: " + age)', 'Identifies TypeError from concatenating str and int; shows str(age) or an f-string.'),
    ('X01', 'exercise', 'Give me a practice exercise about for loops that is suitable for a beginner.', 'Clear achievable loop task, difficulty, example or expected behavior, and hint without full solution.'),
    ('X02', 'exercise', 'Give me a practice exercise about writing a function that adds two numbers.', 'Clear two-number addition task, requirements, example and hint without full solution.'),
    ('X03', 'exercise', 'Give me a practice exercise about finding the largest number in a nonempty list.', 'Clear list task, nonempty assumption, appropriate example and hint without full solution.'),
    ('F01', 'feedback', 'Review my solution. Task: write a function that returns the sum of two numbers.\ndef add(a, b):\n    return a + b', 'Correctly assesses the solution as correct, explains why and provides constructive feedback.'),
    ('F02', 'feedback', 'Review my solution. Task: write a function that returns the sum of two numbers.\ndef add(a, b):\n    return a - b', 'Identifies subtraction rather than addition; recognizes valid function structure and suggests +.'),
    ('F03', 'feedback', 'Review my solution. Task: write a function that returns True for even integers and False otherwise.\ndef is_even(n):\n    if n % 2 == 0:\n        return True', 'Recognizes correct even check but missing False return for odd integers; gives constructive correction.'),
]
FIELDS = ['case_id', 'expected_mode', 'actual_mode', 'intent_correct', 'status', 'prompt', 'reference', 'response', 'model', 'input_tokens', 'cached_input_tokens', 'output_tokens', 'total_tokens', 'estimated_cost_usd', 'response_time_seconds', *SCORES, 'notes', 'error_type']


def save(rows):
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    temporary = RESULTS.with_suffix('.tmp')
    with temporary.open('w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(RESULTS)


def load():
    with RESULTS.open(newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def run():
    if RESULTS.exists():
        print(f'Results already exist: {RESULTS}')
        print('Rename the existing CSV before starting a new evaluation.')
        return
    from tutor.llm_client import LLMClient
    from tutor.modules import Tutor
    from tutor.router import detect_mode
    from openai import OpenAIError
    tutor = Tutor(LLMClient())
    rows = []
    for case_id, expected, prompt, reference in CASES:
        tutor.reset()
        actual = detect_mode(prompt)
        row = dict(case_id=case_id, expected_mode=expected,
                   actual_mode=actual, intent_correct=int(actual == expected),
                   prompt=prompt, reference=reference)
        print(f'{case_id}: {expected} -> {actual}', flush=True)
        try:
            result = tutor.respond(prompt)
            row.update(status='success', actual_mode=result['mode'],
                       intent_correct=int(result['mode'] == expected),
                       response=result['answer'], model=result['model'],
                       input_tokens=result['input_tokens'],
                       cached_input_tokens=result['cached_input_tokens'],
                       output_tokens=result['output_tokens'],
                       total_tokens=result['total_tokens'],
                       estimated_cost_usd=result['estimated_cost'],
                       response_time_seconds=result['response_time'])
        except (OpenAIError, RuntimeError, ValueError) as exc:
            row.update(status='failed', error_type=type(exc).__name__)
            print(f'  Request failed: {type(exc).__name__}')
        rows.append(row)
        save(rows)
    print(f'\nSaved {len(rows)} cases to {RESULTS}')
    print('Next: python evaluate.py score')


def rating(name):
    while True:
        value = input(f'{name.replace("_", " ").title()} (1-5, q to stop): ').strip()
        if value.lower() == 'q':
            return None
        if value in ('1', '2', '3', '4', '5'):
            return value
        print('Enter a number from 1 to 5, or q.')


def score():
    rows = load()
    for row in rows:
        if row['status'] != 'success' or all(row[key] in ('1','2','3','4','5') for key in SCORES):
            continue
        print('\n' + '=' * 65)
        print(f"{row['case_id']} | {row['expected_mode']} -> {row['actual_mode']}")
        print(f"\nPROMPT:\n{row['prompt']}\n\nREFERENCE CRITERIA:\n{row['reference']}")
        print(f"\nMODEL RESPONSE:\n{row['response']}\n")
        print('5 = excellent, 4 = good, 3 = adequate, 2 = poor, 1 = incorrect/unhelpful.')
        ratings = {}
        for key in SCORES:
            value = rating(key)
            if value is None:
                print('Stopped. Previously completed ratings are saved.')
                return
            ratings[key] = value
        row.update(ratings)
        row['notes'] = input('Optional justification / observed issue: ').strip()
        save(rows)
    print('\nScoring finished for all available successful responses.')
    print('Next: python evaluate.py summary')


def summarize():
    rows = load()
    successful = [r for r in rows if r['status'] == 'success']
    rated = [r for r in successful if all(r[k] in ('1','2','3','4','5') for k in SCORES)]
    print(f'Cases recorded: {len(rows)}/{len(CASES)}')
    print(f'Successful requests: {len(successful)}/{len(rows)}')
    print(f'Failed requests: {len(rows)-len(successful)}')
    print(f'Human-rated responses: {len(rated)}/{len(successful)}')
    if rows:
        correct = sum(r['intent_correct'] == '1' for r in rows)
        print(f'Intent accuracy: {correct}/{len(rows)} ({100*correct/len(rows):.1f}%)')
    print('\nMode           Rated   Correctness   Clarity   Usefulness')
    for mode in ('explain','example','debug','exercise','feedback','overall'):
        group = [r for r in rated if mode == 'overall' or r['expected_mode'] == mode]
        averages = [f'{mean(int(r[k]) for r in group):.2f}' if group else 'N/A' for k in SCORES]
        print(f'{mode:<14} {len(group):>5} {averages[0]:>13} {averages[1]:>9} {averages[2]:>12}')
    if rated:
        total = sum(int(r[k]) for r in rated for k in SCORES)
        print(f'\nQuality points: {total}/{15*len(rated)} (rated responses only)')
    print('\nPerformance (successful requests with available measurements):')
    for key, label, decimals in (
        ('response_time_seconds','Response time (seconds)', 2),
        ('input_tokens','Input tokens', 1),
        ('cached_input_tokens','Cached input tokens', 1),
        ('output_tokens','Output tokens', 1),
        ('total_tokens','Total tokens', 1),
        ('estimated_cost_usd','Estimated cost (USD)', 6),
    ):
        values = [float(r[key]) for r in successful if r[key] != '']
        if values:
            print(f'{label}: average={mean(values):.{decimals}f}, total={sum(values):.{decimals}f}, n={len(values)}')
        else:
            print(f'{label}: unavailable')
    if len(rows) != len(CASES) or len(rated) != len(CASES):
        print('\nNote: evaluation is incomplete; do not present partial ratings as all 15 cases.')
    print('Cost excludes unrecorded/failed requests and is not a billing statement.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['run','score','summary'])
    args = parser.parse_args()
    if args.action != 'run' and not RESULTS.exists():
        parser.error('No evaluation results yet. Run python evaluate.py run first.')
    {'run': run, 'score': score, 'summary': summarize}[args.action]()


if __name__ == '__main__':
    main()

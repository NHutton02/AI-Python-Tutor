from unittest.mock import Mock

import pytest

from tutor.router import detect_mode
from tutor.modules import Tutor, MODULE_PROMPTS


@pytest.mark.parametrize(
    "student_input, expected_mode",
    [
        ("Explain what a variable is.", "explain"),
        ("What is a Python list?", "explain"),
        ("How does a while loop work?", "explain"),
        ("Show me a for loop.", "example"),
        ("Give me an example of a function.", "example"),
        ("Why is my code not working?", "debug"),
        ("I am getting an IndexError.", "debug"),
        ("Fix my code.", "debug"),
        ("Give me an exercise about lists.", "exercise"),
        ("Quiz me on Python functions.", "exercise"),
        ("Give me a practice problem.", "exercise"),
        ("Here is my solution.", "feedback"),
        ("Check my answer.", "feedback"),
        ("Is this correct?", "feedback"),
        ("I need help with Python.", "explain")
    ]
)
def test_intent_detection(student_input, expected_mode):
    assert detect_mode(student_input) == expected_mode


def test_code_after_exercise():
    code = "def square(n):\n    return n * n"

    assert detect_mode(code, "exercise") == "feedback"


def test_code_without_exercise():
    code = "def square(n):\n    return n * n"

    assert detect_mode(code) == "debug"


def test_follow_up_question():
    assert detect_mode(
        "Can you make it simpler?",
        "explain"
    ) == "explain"


def test_manual_mode_override():
    client = Mock()
    client.send_message.return_value = {
        "answer": "Mock response"
    }

    tutor = Tutor(client)

    result = tutor.respond(
        "What is a list?",
        selected_mode="example"
    )

    assert result["mode"] == "example"

    client.send_message.assert_called_once_with(
        "What is a list?",
        module_prompt=MODULE_PROMPTS["example"]
    )


def test_invalid_manual_mode():
    tutor = Tutor(Mock())

    with pytest.raises(ValueError):
        tutor.respond("Hello", selected_mode="invalid")


def test_failed_request_preserves_mode():
    client = Mock()
    tutor = Tutor(client)
    tutor.previous_mode = "exercise"

    client.send_message.side_effect = RuntimeError(
        "Request failed"
    )

    with pytest.raises(RuntimeError):
        tutor.respond("Explain lists.")

    assert tutor.previous_mode == "exercise"


def test_reset_clears_tutoring_state():
    client = Mock()
    tutor = Tutor(client)

    tutor.previous_mode = "exercise"
    tutor.reset()

    assert tutor.previous_mode is None
    client.reset_history.assert_called_once()

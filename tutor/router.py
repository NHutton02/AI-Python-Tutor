import re


MODES = {
    "explain",
    "example",
    "debug",
    "exercise",
    "feedback"
}


def contains_any(text, phrases):
    """Check whether text contains any of the given phrases."""
    return any(phrase in text for phrase in phrases)


def looks_like_code(text):
    """Identify common patterns in introductory Python code."""

    pattern = (
        r"(?m)^\s*(def\s+\w+\s*\(|"
        r"for\s+.+:|while\s+.+:|"
        r"if\s+.+:|print\s*\(|"
        r"return\b|\w+\s*=(?!=))"
    )

    return bool(
        "```" in text or re.search(pattern, text)
    )


def detect_mode(user_input, previous_mode=None):
    """Classify student input into a tutoring mode."""

    text = user_input.lower().strip()
    has_code = looks_like_code(user_input)

    # Explicit debugging requests
    if contains_any(text, (
        "debug",
        "traceback",
        "syntaxerror",
        "typeerror",
        "indexerror",
        "nameerror",
        "valueerror",
        "not working",
        "doesn't work",
        "why is my code",
        "fix my code",
        "getting an error"
    )):
        return "debug"

    # Explicit exercise requests
    if contains_any(text, (
        "give me an exercise",
        "give me a problem",
        "practice problem",
        "practice exercise",
        "create an exercise",
        "generate an exercise",
        "quiz me",
        "challenge me",
        "another exercise"
    )):
        return "exercise"

    # Explicit feedback requests
    if contains_any(text, (
        "my solution",
        "my answer",
        "is this correct",
        "is my code correct",
        "check my code",
        "check my answer",
        "evaluate my",
        "review my",
        "give me feedback",
        "grade my"
    )):
        return "feedback"

    # Explicit requests for code examples
    if contains_any(text, (
        "show me",
        "give me an example",
        "code example",
        "example of",
        "demonstrate",
        "write an example"
    )):
        return "example"

    # Explicit concept questions
    if contains_any(text, (
        "explain",
        "what is",
        "what are",
        "what does",
        "difference between",
        "how does"
    )):
        return "explain"

    # Code submitted after an exercise or feedback
    if has_code:
        if previous_mode in ("exercise", "feedback"):
            return "feedback"

        return "debug"

    # Continue an existing tutoring interaction
    if previous_mode in MODES:
        return previous_mode

    # Default mode for general Python questions
    return "explain"

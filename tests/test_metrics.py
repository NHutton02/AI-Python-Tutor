import csv

import pytest

from tutor.metrics import calculate_cost, log_interaction


@pytest.mark.parametrize(
    "input_tokens, output_tokens, cached_tokens, expected",
    [
        (0, 0, 0, 0.0),
        (1000, 500, 0, 0.003),
        (1000, 500, 200, 0.002865),
        (1000, 500, 1000, 0.002325)
    ]
)
def test_calculate_cost(
    input_tokens,
    output_tokens,
    cached_tokens,
    expected
):
    result = calculate_cost(
        input_tokens,
        output_tokens,
        cached_tokens
    )

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "input_tokens, output_tokens, cached_tokens",
    [
        (-100, 50, 0),
        (100, -50, 0),
        (100, 50, 200)
    ]
)
def test_invalid_token_counts(
    input_tokens,
    output_tokens,
    cached_tokens
):
    with pytest.raises(ValueError):
        calculate_cost(
            input_tokens,
            output_tokens,
            cached_tokens
        )


def test_unknown_model():
    assert calculate_cost(
        1000,
        500,
        model="unknown-model"
    ) is None


def test_log_interaction(tmp_path):
    log_file = tmp_path / "usage_log.csv"

    result = {
        "model": "gpt-5.4-mini",
        "mode": "explain",
        "module": "Concept Explainer",
        "input_tokens": 1000,
        "cached_input_tokens": 0,
        "output_tokens": 500,
        "total_tokens": 1500,
        "estimated_cost": 0.003,
        "response_time": 1.25
    }

    log_interaction(result, log_file)
    log_interaction(result, log_file)

    with log_file.open(
        newline="",
        encoding="utf-8"
    ) as file:

        rows = list(csv.DictReader(file))

    assert len(rows) == 2
    assert rows[0]["mode"] == "explain"
    assert rows[0]["total_tokens"] == "1500"

    assert float(
        rows[0]["estimated_cost_usd"]
    ) == pytest.approx(0.003)

    assert float(
        rows[0]["response_time_seconds"]
    ) == pytest.approx(1.25)

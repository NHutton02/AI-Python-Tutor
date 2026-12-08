import csv
from datetime import datetime, timezone
from pathlib import Path


# GPT-5.4 mini standard pricing per million tokens
# Verified December 7, 2026
INPUT_PRICE = 0.75
CACHED_INPUT_PRICE = 0.075
OUTPUT_PRICE = 4.50

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOG_FILE = PROJECT_ROOT / "evaluation" / "usage_log.csv"


def calculate_cost(
    input_tokens,
    output_tokens,
    cached_input_tokens=0,
    model="gpt-5.4-mini"
):
    """Calculate the estimated API cost in USD."""

    if model != "gpt-5.4-mini":
        return None

    if input_tokens is None or output_tokens is None:
        return None

    if min(input_tokens, output_tokens, cached_input_tokens) < 0:
        raise ValueError("Token counts cannot be negative.")

    if cached_input_tokens > input_tokens:
        raise ValueError(
            "Cached tokens cannot exceed total input tokens."
        )

    uncached_tokens = input_tokens - cached_input_tokens

    input_cost = uncached_tokens * INPUT_PRICE
    cached_cost = cached_input_tokens * CACHED_INPUT_PRICE
    output_cost = output_tokens * OUTPUT_PRICE

    return (
        input_cost + cached_cost + output_cost
    ) / 1_000_000


def log_interaction(result, log_file=LOG_FILE):
    """Append interaction metrics to a CSV file."""

    log_file = Path(log_file)
    log_file.parent.mkdir(parents=True, exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "model": result["model"],
        "mode": result["mode"],
        "module": result["module"],
        "input_tokens": result["input_tokens"],
        "cached_input_tokens": result["cached_input_tokens"],
        "output_tokens": result["output_tokens"],
        "total_tokens": result["total_tokens"],
        "estimated_cost_usd": result["estimated_cost"],
        "response_time_seconds": round(
            result["response_time"], 4
        )
    }

    write_header = (
        not log_file.exists() or log_file.stat().st_size == 0
    )

    with log_file.open(
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=record.keys()
        )

        if write_header:
            writer.writeheader()

        writer.writerow(record)

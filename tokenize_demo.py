import os

import tiktoken
from dotenv import load_dotenv


def main():
    load_dotenv()

    model = os.getenv(
        "OPENAI_MODEL",
        "gpt-5.4-mini"
    )

    try:
        encoding = tiktoken.encoding_for_model(model)
        fallback = False
    except KeyError:
        encoding = tiktoken.get_encoding("o200k_base")
        fallback = True

    print("=" * 60)
    print("         AI PYTHON TUTOR - TOKENIZATION DEMO")
    print("=" * 60)

    print(f"\nModel: {model}")
    print(f"Encoding: {encoding.name}")

    if fallback:
        print("Using a compatible fallback encoding.")
        print("Token counts should be treated as estimates.")

    examples = [
        "What is a Python variable?",
        "Explain how a for loop works in Python.",
        "for i in range(5):\n    print(i)"
    ]

    for text in examples:
        tokens = encoding.encode_ordinary(text)

        print("\n" + "-" * 60)
        print(f"Original text:\n{text}")

        print(f"\nCharacter count: {len(text)}")
        print(f"Word count: {len(text.split())}")
        print(f"Token count: {len(tokens)}")

        print(f"\nToken IDs:\n{tokens}")

        print("\nIndividual token pieces:")

        for token in tokens:
            piece = encoding.decode_single_token_bytes(
                token
            ).decode("utf-8", errors="replace")

            print(f"  {token}: {piece!r}")

        reconstructed = encoding.decode(tokens)

        print(f"\nReconstructed text:\n{reconstructed}")

        print(
            f"Round-trip successful: "
            f"{reconstructed == text}"
        )


if __name__ == "__main__":
    main()

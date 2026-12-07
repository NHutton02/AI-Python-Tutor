from openai import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    RateLimitError
)

from tutor.llm_client import LLMClient
from tutor.modules import Tutor
from tutor.router import MODES


def display_welcome():
    """Display application information and commands."""

    print("=" * 55)
    print("             AI PYTHON TUTOR")
    print("       COSC 461 Artificial Intelligence")
    print("=" * 55)

    print("\nWelcome! I can help you learn Python programming.")
    print("Enter a question for automatic tutoring mode selection.")

    print("\nTutoring commands:")
    print("  /explain  - Explain Python concepts")
    print("  /example  - Generate code examples")
    print("  /debug    - Debug Python code")
    print("  /exercise - Generate practice exercises")
    print("  /feedback - Evaluate student solutions")
    print("  /paste    - Enter multiline text or code")

    print("\nGeneral commands:")
    print("  /help     - Display available commands")
    print("  /reset    - Clear conversation history")
    print("  /exit     - Exit the application")
    print()


def read_multiline():
    """Collect multiple lines while preserving indentation."""

    print("Enter your question or code.")
    print("Enter /end on a separate line when finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip() == "/end":
            break

        lines.append(line)

    return "\n".join(lines)


def display_response(result):
    """Display tutoring responses and performance metrics."""

    print(f"\nTutoring Module: {result['module']}")
    print("-" * 55)
    print(f"Tutor:\n{result['answer']}")

    print("\n" + "-" * 55)
    print(f"Input tokens: {result['input_tokens']}")
    print(f"Output tokens: {result['output_tokens']}")
    print(f"Total tokens: {result['total_tokens']}")
    print(
        f"Response time: "
        f"{result['response_time']:.2f} seconds"
    )
    print("-" * 55 + "\n")


def main():
    """Run the interactive AI tutor."""

    try:
        llm_client = LLMClient()
        tutor = Tutor(llm_client)
    except RuntimeError as error:
        print(f"Configuration error: {error}")
        return

    display_welcome()
    print(f"Active model: {llm_client.model}\n")

    while True:
        try:
            user_input = input("Student: ").strip()
            selected_mode = None

            if not user_input:
                print("Please enter a question.\n")
                continue

            if user_input.lower() == "/exit":
                print("\nThank you for using AI Python Tutor!")
                break

            if user_input.lower() == "/reset":
                tutor.reset()
                print("\nConversation history cleared.\n")
                continue

            if user_input.lower() == "/help":
                display_welcome()
                continue

            if user_input.startswith("/"):
                parts = user_input.split(maxsplit=1)

                command = parts[0][1:].lower()
                argument = parts[1] if len(parts) > 1 else ""

                if command == "paste":
                    user_input = (
                        argument if argument else read_multiline()
                    )

                elif command in MODES:
                    selected_mode = command

                    user_input = (
                        argument if argument else read_multiline()
                    )

                else:
                    print("Unknown command. Enter /help.\n")
                    continue

            if not user_input.strip():
                print("Please enter a question or code.\n")
                continue

            print("\nTutor is generating a response...\n")

            result = tutor.respond(
                user_input,
                selected_mode=selected_mode
            )

            display_response(result)

        except AuthenticationError:
            print("Authentication failed. Check your API key.")
            break

        except RateLimitError:
            print("Rate limit or API quota exceeded.\n")

        except APIConnectionError:
            print("Unable to connect to OpenAI. Check your network.\n")

        except APIStatusError as error:
            print(f"API request failed: HTTP {error.status_code}\n")

        except (RuntimeError, ValueError) as error:
            print(f"Application error: {error}\n")

        except (KeyboardInterrupt, EOFError):
            print("\nAI Python Tutor closed.")
            break


if __name__ == "__main__":
    main()

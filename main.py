from openai import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    RateLimitError
)

from tutor.llm_client import LLMClient


def display_welcome():
    """Display application information and instructions."""

    print("=" * 55)
    print("             AI PYTHON TUTOR")
    print("       COSC 461 Artificial Intelligence")
    print("=" * 55)

    print("\nWelcome! I can help you learn Python programming.")
    print("Ask a question about introductory Python topics.")

    print("\nAvailable commands:")
    print("  /help  - Display available commands")
    print("  /reset - Clear conversation history")
    print("  /exit  - Exit the application")
    print()


def main():
    """Run the interactive AI tutor."""

    try:
        tutor = LLMClient()
    except RuntimeError as error:
        print(f"Configuration error: {error}")
        return

    display_welcome()

    print(f"Active model: {tutor.model}\n")

    while True:
        try:
            user_input = input("Student: ").strip()

            if not user_input:
                print("Please enter a question.\n")
                continue

            if user_input.lower() == "/exit":
                print("\nThank you for using AI Python Tutor!")
                break

            if user_input.lower() == "/reset":
                tutor.reset_history()
                print("\nConversation history cleared.\n")
                continue

            if user_input.lower() == "/help":
                display_welcome()
                continue

            if user_input.startswith("/"):
                print("Unknown command. Enter /help for assistance.\n")
                continue

            print("\nTutor is generating a response...\n")

            result = tutor.send_message(user_input)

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

        except AuthenticationError:
            print("Authentication failed. Check your API key.")
            break

        except RateLimitError:
            print("Rate limit or API quota exceeded.\n")

        except APIConnectionError:
            print("Unable to connect to OpenAI. Check your network.\n")

        except APIStatusError as error:
            print(f"API request failed: HTTP {error.status_code}\n")

        except RuntimeError as error:
            print(f"Response error: {error}\n")

        except (KeyboardInterrupt, EOFError):
            print("\nAI Python Tutor closed.")
            break


if __name__ == "__main__":
    main()

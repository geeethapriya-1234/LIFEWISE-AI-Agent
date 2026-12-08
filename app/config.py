
import os


def get_api_key():
    key = os.getenv("OPENAI_API_KEY")

    if not key:
        print("API key not configured.")
        return None

    return key


if __name__ == "__main__":
    key = get_api_key()

    if key:
        print("OpenAI API key detected.")
    else:
        print("Agent is ready for API configuration.")

import os
from dotenv import load_dotenv
from google import genai


def main() -> None:
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("gemini_api_key")
    if not api_key:
        print("missing GEMINI_API_KEY")
        return

    client = genai.Client(api_key=api_key)
    print("models supporting generateContent")
    for model in client.models.list():
        if "generateContent" in (model.supported_actions or []):
            print(model.name)


if __name__ == "__main__":
    main()

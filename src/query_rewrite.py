import os

from dotenv import load_dotenv
from google import genai


def rewrite_query(query: str) -> str:
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("gemini_api_key")
    model_name = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")

    if not api_key:
        print("missing GEMINI_API_KEY")
        return query

    if not model_name.startswith("models/"):
        model_name = f"models/{model_name}"

    prompt = (
        "rewrite the user query to improve retrieval. keep it short. "
        "return only the rewritten query text.\n\n"
        f"query: {query}\n"
    )

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model=model_name, contents=prompt)
        rewritten = response.text.strip()
        return rewritten or query
    except Exception as exc:
        print(f"rewrite error: {exc}")
        return query

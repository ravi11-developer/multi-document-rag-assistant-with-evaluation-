import os

from dotenv import load_dotenv
from google import genai


def build_prompt(query: str, contexts: list[dict]) -> str:
    context_lines = []
    for ctx in contexts:
        header = f"source: {ctx['doc_id']} page {ctx['page']} chunk {ctx['chunk_id']}"
        context_lines.append(header)
        context_lines.append(ctx["text"])
        context_lines.append("---")

    context_block = "\n".join(context_lines)
    prompt = (
        "you are a helpful assistant. answer only using the context. "
        "cite sources as [doc_id:page]. if the context is missing, say you do not know.\n\n"
        f"question: {query}\n\n"
        f"context:\n{context_block}\n\n"
        "answer:"
    )
    return prompt


def generate_answer(query: str, contexts: list[dict]) -> str:
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("gemini_api_key")
    model_name = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")
    prompt = build_prompt(query, contexts)

    try:
        if not api_key:
            return "missing GEMINI_API_KEY in environment"

        if not model_name.startswith("models/"):
            model_name = f"models/{model_name}"

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
        )
        return response.text
    except Exception as exc:
        print(f"llm error: {exc}")
        return "llm not available. check GEMINI_API_KEY and GEMINI_MODEL."

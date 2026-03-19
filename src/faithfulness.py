import os
from dotenv import load_dotenv
from google import genai


def build_faithfulness_prompt(answer: str, contexts: list[dict]) -> str:
    context_lines = []
    for ctx in contexts:
        header = f"source: {ctx['doc_id']} page {ctx['page']} chunk {ctx['chunk_id']}"
        context_lines.append(header)
        context_lines.append(ctx["text"])
        context_lines.append("---")

    context_block = "\n".join(context_lines)
    prompt = (
        "judge if the answer is fully supported by the context. "
        "respond with json: {\"supported\": true/false, \"reason\": \"...\"}.\n\n"
        f"context:\n{context_block}\n\n"
        f"answer:\n{answer}\n"
    )
    return prompt


def check_faithfulness(answer: str, contexts: list[dict]) -> dict:
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("gemini_api_key")
    model_name = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")

    if not api_key:
        return {"supported": False, "reason": "missing GEMINI_API_KEY"}

    if not model_name.startswith("models/"):
        model_name = f"models/{model_name}"

    prompt = build_faithfulness_prompt(answer, contexts)

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model=model_name, contents=prompt)
        text = response.text.strip()
        return {"raw": text}
    except Exception as exc:
        return {"supported": False, "reason": f"llm error: {exc}"}

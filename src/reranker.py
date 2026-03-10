import numpy as np
from sentence_transformers import CrossEncoder


def rerank(query: str, chunks: list[dict], model_name: str, top_n: int) -> list[dict]:
    if not chunks:
        return []

    model = CrossEncoder(model_name)
    pairs = [(query, chunk["text"]) for chunk in chunks]
    scores = model.predict(pairs)

    reranked = []
    for chunk, score in zip(chunks, scores):
        item = dict(chunk)
        item["rerank_score"] = float(score)
        reranked.append(item)

    reranked.sort(key=lambda item: item["rerank_score"], reverse=True)
    return reranked[:top_n]


def select_top_n(chunks: list[dict], top_n: int) -> list[dict]:
    return chunks[:top_n]


def compare_rerank(
    query: str,
    initial: list[dict],
    reranked: list[dict],
) -> dict:
    return {
        "query": query,
        "initial": [item["chunk_id"] for item in initial],
        "reranked": [item["chunk_id"] for item in reranked],
    }

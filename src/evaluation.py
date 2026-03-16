import json
from pathlib import Path

from src.retriever import run_retrieval


def read_jsonl(path: Path) -> list[dict]:
    records = []
    with path.open("r", encoding="utf-8") as file_handle:
        for line in file_handle:
            if not line.strip():
                continue
            records.append(json.loads(line))
    return records


def precision_at_k(retrieved: list[str], expected: set[str], k: int) -> float:
    if k <= 0:
        return 0.0
    top_k = retrieved[:k]
    hits = sum(1 for item in top_k if item in expected)
    return hits / k


def mrr_at_k(retrieved: list[str], expected: set[str], k: int) -> float:
    top_k = retrieved[:k]
    for rank, item in enumerate(top_k, start=1):
        if item in expected:
            return 1.0 / rank
    return 0.0


def evaluate_queries(
    queries_path: Path,
    index_path: Path,
    metadata_path: Path,
    embed_model: str,
    top_k: int,
) -> dict:
    queries = read_jsonl(queries_path)
    if not queries:
        return {"precision_at_k": 0.0, "mrr": 0.0, "count": 0}

    precision_scores = []
    mrr_scores = []

    for item in queries:
        query = item["query"]
        expected = set(item.get("expected_chunk_ids", []))
        results = run_retrieval(
            query=query,
            index_path=index_path,
            metadata_path=metadata_path,
            model_name=embed_model,
            top_k=top_k,
        )
        retrieved = [res["chunk_id"] for res in results]

        precision_scores.append(precision_at_k(retrieved, expected, top_k))
        mrr_scores.append(mrr_at_k(retrieved, expected, top_k))

    precision_avg = sum(precision_scores) / len(precision_scores)
    mrr_avg = sum(mrr_scores) / len(mrr_scores)

    return {
        "precision_at_k": precision_avg,
        "mrr": mrr_avg,
        "count": len(queries),
    }

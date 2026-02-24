import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


def read_jsonl(path: Path) -> list[dict]:
    records = []
    with path.open("r", encoding="utf-8") as file_handle:
        for line in file_handle:
            if not line.strip():
                continue
            records.append(json.loads(line))
    return records


def load_index(index_path: Path) -> faiss.Index:
    return faiss.read_index(str(index_path))


def load_metadata(metadata_path: Path) -> list[dict]:
    return read_jsonl(metadata_path)


def embed_query(query: str, model_name: str) -> np.ndarray:
    model = SentenceTransformer(model_name)
    embedding = model.encode([query])
    return np.asarray(embedding, dtype=np.float32)


def retrieve_top_k(
    query: str,
    index: faiss.Index,
    metadata: list[dict],
    model_name: str,
    top_k: int,
) -> list[dict]:
    query_vec = embed_query(query, model_name=model_name)
    distances, indices = index.search(query_vec, top_k)

    results = []
    for rank, idx in enumerate(indices[0]):
        if idx < 0 or idx >= len(metadata):
            continue
        item = metadata[idx]
        results.append(
            {
                "rank": rank + 1,
                "index_id": idx,
                "distance": float(distances[0][rank]),
                **item,
            }
        )
    return results


def print_results(results: list[dict]) -> None:
    if not results:
        print("no results")
        return

    for item in results:
        print(
            f"rank={item['rank']} distance={item['distance']:.4f} "
            f"doc_id={item['doc_id']} page={item['page']} chunk_id={item['chunk_id']}"
        )


def run_retrieval(
    query: str,
    index_path: Path,
    metadata_path: Path,
    model_name: str,
    top_k: int,
) -> list[dict]:
    print("loading index + metadata")
    index = load_index(index_path)
    metadata = load_metadata(metadata_path)
    print(f"metadata records: {len(metadata)}")

    print(f"query: {query}")
    results = retrieve_top_k(
        query=query,
        index=index,
        metadata=metadata,
        model_name=model_name,
        top_k=top_k,
    )
    print_results(results)
    return results


if __name__ == "__main__":
    query = "what is reranking in rag"
    index_path = Path("data/processed/faiss.index")
    metadata_path = Path("data/processed/chunk_metadata.jsonl")
    model_name = "sentence-transformers/all-MiniLM-L6-v2"

    run_retrieval(
        query=query,
        index_path=index_path,
        metadata_path=metadata_path,
        model_name=model_name,
        top_k=5,
    )

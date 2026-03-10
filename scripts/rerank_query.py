import argparse
import json
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from src.reranker import compare_rerank, rerank, select_top_n
from src.retriever import run_retrieval


def read_jsonl(path: Path) -> list[dict]:
    records = []
    with path.open("r", encoding="utf-8") as file_handle:
        for line in file_handle:
            if not line.strip():
                continue
            records.append(json.loads(line))
    return records


def load_chunk_texts(chunks_path: Path) -> dict:
    chunks = read_jsonl(chunks_path)
    return {chunk["chunk_id"]: chunk["text"] for chunk in chunks}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="retrieve then rerank")
    parser.add_argument("--query", required=True)
    parser.add_argument("--index", default="data/processed/faiss.index")
    parser.add_argument("--metadata", default="data/processed/chunk_metadata.jsonl")
    parser.add_argument("--chunks", default="data/processed/chunks_512_10.jsonl")
    parser.add_argument(
        "--embed-model",
        default="sentence-transformers/all-MiniLM-L6-v2",
    )
    parser.add_argument(
        "--rerank-model",
        default="cross-encoder/ms-marco-MiniLM-L-6-v2",
    )
    parser.add_argument("--top-k", type=int, default=20)
    parser.add_argument("--top-n", type=int, default=5)
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    results = run_retrieval(
        query=args.query,
        index_path=Path(args.index),
        metadata_path=Path(args.metadata),
        model_name=args.embed_model,
        top_k=args.top_k,
    )

    chunk_texts = load_chunk_texts(Path(args.chunks))
    enriched = []
    for item in results:
        chunk_id = item["chunk_id"]
        text = chunk_texts.get(chunk_id, "")
        enriched.append(
            {
                "chunk_id": chunk_id,
                "doc_id": item["doc_id"],
                "page": item["page"],
                "distance": item["distance"],
                "text": text,
            }
        )

    initial = select_top_n(enriched, args.top_n)
    reranked = rerank(
        query=args.query,
        chunks=enriched,
        model_name=args.rerank_model,
        top_n=args.top_n,
    )

    print("initial")
    for item in initial:
        print(f"{item['chunk_id']} distance={item['distance']:.4f}")

    print("\nreranked")
    for item in reranked:
        print(f"{item['chunk_id']} score={item['rerank_score']:.4f}")

    print("\ncompare")
    print(json.dumps(compare_rerank(args.query, initial, reranked), indent=2))


if __name__ == "__main__":
    main()

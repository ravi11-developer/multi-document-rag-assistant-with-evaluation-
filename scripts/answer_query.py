import argparse
import json
import sys
import time
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from src.generation import generate_answer
from src.run_log import log_run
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
    parser = argparse.ArgumentParser(description="retrieve and answer")
    parser.add_argument("--query", required=True)
    parser.add_argument("--index", default="data/processed/faiss.index")
    parser.add_argument("--metadata", default="data/processed/chunk_metadata.jsonl")
    parser.add_argument("--chunks", default="data/processed/chunks_512_10.jsonl")
    parser.add_argument(
        "--model",
        default="sentence-transformers/all-MiniLM-L6-v2",
    )
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--log-path", default="logs/runs.jsonl")
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    start = time.time()

    results = run_retrieval(
        query=args.query,
        index_path=Path(args.index),
        metadata_path=Path(args.metadata),
        model_name=args.model,
        top_k=args.top_k,
    )

    chunk_texts = load_chunk_texts(Path(args.chunks))
    contexts = []
    for item in results:
        chunk_id = item["chunk_id"]
        text = chunk_texts.get(chunk_id, "")
        contexts.append(
            {
                "doc_id": item["doc_id"],
                "page": item["page"],
                "chunk_id": chunk_id,
                "text": text,
            }
        )

    answer = generate_answer(args.query, contexts)
    latency_ms = int((time.time() - start) * 1000)
    log_run(
        query=args.query,
        retrieved=results,
        reranked=[],
        answer=answer,
        latency_ms=latency_ms,
        log_path=Path(args.log_path),
    )
    print("\nanswer\n")
    print(answer)


if __name__ == "__main__":
    main()

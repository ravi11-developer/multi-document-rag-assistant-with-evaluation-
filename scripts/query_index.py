import argparse
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from src.retriever import run_retrieval


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="query faiss index")
    parser.add_argument("--query", required=True)
    parser.add_argument("--index", default="data/processed/faiss.index")
    parser.add_argument("--metadata", default="data/processed/chunk_metadata.jsonl")
    parser.add_argument(
        "--model",
        default="sentence-transformers/all-MiniLM-L6-v2",
    )
    parser.add_argument("--top-k", type=int, default=5)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_retrieval(
        query=args.query,
        index_path=Path(args.index),
        metadata_path=Path(args.metadata),
        model_name=args.model,
        top_k=args.top_k,
    )


if __name__ == "__main__":
    main()

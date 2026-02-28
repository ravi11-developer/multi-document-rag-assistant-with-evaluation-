import argparse
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from src.embeddings import build_index_from_chunks


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="build faiss index from chunks")
    parser.add_argument("--chunks", default="data/processed/chunks_512_10.jsonl")
    parser.add_argument("--index", default="data/processed/faiss.index")
    parser.add_argument("--metadata", default="data/processed/chunk_metadata.jsonl")
    parser.add_argument(
        "--model",
        default="sentence-transformers/all-MiniLM-L6-v2",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    build_index_from_chunks(
        chunks_path=Path(args.chunks),
        index_path=Path(args.index),
        metadata_path=Path(args.metadata),
        model_name=args.model,
    )


if __name__ == "__main__":
    main()

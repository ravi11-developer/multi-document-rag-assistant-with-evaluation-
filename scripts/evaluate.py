import argparse
import json
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from src.evaluation import evaluate_queries


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="evaluate retrieval metrics")
    parser.add_argument("--queries", default="data/eval/queries.jsonl")
    parser.add_argument("--index", default="data/processed/faiss.index")
    parser.add_argument("--metadata", default="data/processed/chunk_metadata.jsonl")
    parser.add_argument(
        "--embed-model",
        default="sentence-transformers/all-MiniLM-L6-v2",
    )
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--output", default="data/processed/eval_results.json")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    results = evaluate_queries(
        queries_path=Path(args.queries),
        index_path=Path(args.index),
        metadata_path=Path(args.metadata),
        embed_model=args.embed_model,
        top_k=args.top_k,
    )

    print(json.dumps(results, indent=2))

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"wrote: {output_path}")


if __name__ == "__main__":
    main()

import argparse
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from src.pipeline import run_pipeline


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="run end-to-end rag pipeline")
    parser.add_argument("--raw-dir", default="data/raw")
    parser.add_argument("--work-dir", default="data/processed")
    parser.add_argument("--query", required=True)
    parser.add_argument("--chunk-size", type=int, default=512)
    parser.add_argument("--overlap", type=float, default=0.1)
    parser.add_argument(
        "--embed-model",
        default="sentence-transformers/all-MiniLM-L6-v2",
    )
    parser.add_argument("--top-k", type=int, default=5)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    answer = run_pipeline(
        raw_dir=Path(args.raw_dir),
        work_dir=Path(args.work_dir),
        query=args.query,
        chunk_size=args.chunk_size,
        overlap_ratio=args.overlap,
        embed_model=args.embed_model,
        top_k=args.top_k,
    )
    print("\nanswer\n")
    print(answer)


if __name__ == "__main__":
    main()

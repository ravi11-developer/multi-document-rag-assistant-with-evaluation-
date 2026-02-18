import argparse
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from src.chunking import chunk_records, log_chunk_stats, read_jsonl, write_jsonl


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="chunk ingested docs")
    parser.add_argument("--input", default="data/processed/ingested.jsonl")
    parser.add_argument("--output", default="data/processed/chunks.jsonl")
    parser.add_argument("--chunk-size", type=int, default=512)
    parser.add_argument("--overlap", type=float, default=0.1)
    parser.add_argument("--strategy", default="overlap")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output)

    print("loading records")
    records = read_jsonl(input_path)
    print(f"records: {len(records)}")

    chunks = chunk_records(
        records,
        chunk_size=args.chunk_size,
        overlap_ratio=args.overlap,
        strategy=args.strategy,
    )
    log_chunk_stats(chunks)
    write_jsonl(chunks, output_path)
    print(f"wrote: {output_path}")


if __name__ == "__main__":
    main()

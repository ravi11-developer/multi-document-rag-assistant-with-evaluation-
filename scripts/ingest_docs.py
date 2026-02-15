import argparse
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from src.ingest import ingest_raw_dir, write_jsonl


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="ingest raw docs into jsonl")
    parser.add_argument("--raw-dir", default="data/raw")
    parser.add_argument("--output", default="data/processed/ingested.jsonl")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    raw_dir = Path(args.raw_dir)
    output_path = Path(args.output)

    print("starting ingestion")
    records = ingest_raw_dir(raw_dir)
    print(f"records: {len(records)}")

    write_jsonl(records, output_path)
    print(f"wrote: {output_path}")


if __name__ == "__main__":
    main()

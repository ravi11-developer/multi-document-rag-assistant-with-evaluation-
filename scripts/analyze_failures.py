import argparse
import json
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from src.failure_analysis import group_failures, read_jsonl, summarize_failures


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="analyze logged failures")
    parser.add_argument("--log", default="logs/runs.jsonl")
    parser.add_argument("--output", default="data/processed/failure_summary.json")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    runs = read_jsonl(Path(args.log))
    summary = summarize_failures(runs)

    print(json.dumps(summary, indent=2))

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"wrote: {output_path}")

    buckets = group_failures(runs)
    print(f"retrieval_failure: {len(buckets['retrieval_failure'])}")
    print(f"generation_failure: {len(buckets['generation_failure'])}")
    print(f"ok: {len(buckets['ok'])}")


if __name__ == "__main__":
    main()

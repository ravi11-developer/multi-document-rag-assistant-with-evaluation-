import argparse
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from src.query_rewrite import rewrite_query


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="rewrite query for retrieval")
    parser.add_argument("--query", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rewritten = rewrite_query(args.query)
    print(rewritten)


if __name__ == "__main__":
    main()

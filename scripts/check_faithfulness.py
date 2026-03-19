import argparse
import json
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from src.faithfulness import check_faithfulness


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
    parser = argparse.ArgumentParser(description="check answer faithfulness")
    parser.add_argument("--answer", required=True)
    parser.add_argument("--chunks", default="data/processed/chunks_512_10.jsonl")
    parser.add_argument("--chunk-ids", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    chunk_texts = load_chunk_texts(Path(args.chunks))

    contexts = []
    for chunk_id in args.chunk_ids.split(","):
        chunk_id = chunk_id.strip()
        text = chunk_texts.get(chunk_id, "")
        if not text:
            continue
        contexts.append(
            {
                "doc_id": chunk_id.split("_")[0],
                "page": 1,
                "chunk_id": chunk_id,
                "text": text,
            }
        )

    result = check_faithfulness(args.answer, contexts)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

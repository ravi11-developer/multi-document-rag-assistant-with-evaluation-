import json
import re
from pathlib import Path

from pypdf import PdfReader


def clean_text(text: str) -> str:
    text = text.replace("\u00a0", " ")
    text = re.sub(r"\s+", " ", text)
    text = text.strip()
    # TODO: add smarter cleanup for headers and footers
    return text


def load_pdf(path: Path) -> list[dict]:
    reader = PdfReader(str(path))
    records = []
    for page_index, page in enumerate(reader.pages):
        raw_text = page.extract_text() or ""
        cleaned = clean_text(raw_text)
        if not cleaned:
            continue
        records.append(
            {
                "doc_id": path.stem,
                "page": page_index + 1,
                "text": cleaned,
                "source_path": str(path),
            }
        )
    return records


def load_txt(path: Path) -> list[dict]:
    raw_text = path.read_text(encoding="utf-8", errors="ignore")
    cleaned = clean_text(raw_text)
    if not cleaned:
        return []
    return [
        {
            "doc_id": path.stem,
            "page": 1,
            "text": cleaned,
            "source_path": str(path),
        }
    ]


def ingest_raw_dir(raw_dir: Path) -> list[dict]:
    records = []
    for path in sorted(raw_dir.rglob("*")):
        if path.is_dir():
            continue
        if path.suffix.lower() == ".pdf":
            print(f"loading pdf: {path}")
            records.extend(load_pdf(path))
        elif path.suffix.lower() == ".txt":
            print(f"loading txt: {path}")
            records.extend(load_txt(path))
        else:
            print(f"skipping unsupported file: {path}")
    return records


def write_jsonl(records: list[dict], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as file_handle:
        for record in records:
            file_handle.write(json.dumps(record, ensure_ascii=True) + "\n")


if __name__ == "__main__":
    raw_dir = Path("data/raw")
    output_path = Path("data/processed/ingested.jsonl")

    print("starting ingestion")
    records = ingest_raw_dir(raw_dir)
    print(f"records: {len(records)}")

    write_jsonl(records, output_path)
    print(f"wrote: {output_path}")

import json
from pathlib import Path


def simple_tokenize(text: str) -> list[str]:
    return text.split()


def get_token_count(text: str) -> int:
    try:
        import tiktoken

        encoder = tiktoken.get_encoding("cl100k_base")
        return len(encoder.encode(text))
    except Exception:
        return len(simple_tokenize(text))


def chunk_text_tokens(tokens: list[str], chunk_size: int, overlap: int) -> list[list[str]]:
    chunks = []
    start = 0
    while start < len(tokens):
        end = start + chunk_size
        chunks.append(tokens[start:end])
        if end >= len(tokens):
            break
        start = end - overlap
        if start < 0:
            start = 0
    return chunks


def chunk_record(record: dict, chunk_size: int, overlap_ratio: float, strategy: str) -> list[dict]:
    tokens = simple_tokenize(record["text"])
    overlap = int(chunk_size * overlap_ratio)
    overlap = max(0, min(overlap, chunk_size - 1))
    token_chunks = chunk_text_tokens(tokens, chunk_size, overlap)

    chunks = []
    for index, token_chunk in enumerate(token_chunks):
        chunk_text = " ".join(token_chunk)
        chunks.append(
            {
                "chunk_id": f"{record['doc_id']}_{record['page']}_{index}",
                "doc_id": record["doc_id"],
                "page": record["page"],
                "text": chunk_text,
                "source_path": record["source_path"],
                "strategy": strategy,
                "chunk_size": chunk_size,
                "overlap_ratio": overlap_ratio,
            }
        )
    return chunks


def chunk_records(
    records: list[dict],
    chunk_size: int,
    overlap_ratio: float,
    strategy: str,
) -> list[dict]:
    all_chunks = []
    for record in records:
        all_chunks.extend(chunk_record(record, chunk_size, overlap_ratio, strategy))
    return all_chunks


def log_chunk_stats(chunks: list[dict]) -> None:
    lengths = [get_token_count(chunk["text"]) for chunk in chunks]
    if not lengths:
        print("no chunks to log")
        return

    avg_len = sum(lengths) / len(lengths)
    print(f"chunk count: {len(lengths)}")
    print(f"min: {min(lengths)} max: {max(lengths)} avg: {avg_len:.2f}")

    buckets = [0, 64, 128, 256, 512, 1024, 2048]
    counts = {bucket: 0 for bucket in buckets}
    counts[">2048"] = 0
    for length in lengths:
        placed = False
        for bucket in buckets:
            if length <= bucket:
                counts[bucket] += 1
                placed = True
                break
        if not placed:
            counts[">2048"] += 1

    print("length distribution")
    for bucket in buckets:
        print(f"<= {bucket}: {counts[bucket]}")
    print(f"> 2048: {counts['>2048']}")


def read_jsonl(path: Path) -> list[dict]:
    records = []
    with path.open("r", encoding="utf-8") as file_handle:
        for line in file_handle:
            if not line.strip():
                continue
            records.append(json.loads(line))
    return records


def write_jsonl(records: list[dict], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as file_handle:
        for record in records:
            file_handle.write(json.dumps(record, ensure_ascii=True) + "\n")


if __name__ == "__main__":
    input_path = Path("data/processed/ingested.jsonl")
    output_path = Path("data/processed/chunks_512_10.jsonl")

    print("loading records")
    records = read_jsonl(input_path)
    print(f"records: {len(records)}")

    chunks = chunk_records(records, chunk_size=512, overlap_ratio=0.1, strategy="overlap")
    log_chunk_stats(chunks)
    write_jsonl(chunks, output_path)
    print(f"wrote: {output_path}")

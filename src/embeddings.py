import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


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


def embed_texts(texts: list[str], model_name: str) -> np.ndarray:
    print(f"loading model: {model_name}")
    model = SentenceTransformer(model_name)
    embeddings = model.encode(texts, show_progress_bar=True)
    return np.asarray(embeddings, dtype=np.float32)


def build_faiss_index(embeddings: np.ndarray) -> faiss.IndexFlatL2:
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    return index


def build_index_from_chunks(
    chunks_path: Path,
    index_path: Path,
    metadata_path: Path,
    model_name: str,
) -> None:
    chunks = read_jsonl(chunks_path)
    if not chunks:
        print("no chunks to embed")
        return

    texts = [chunk["text"] for chunk in chunks]
    embeddings = embed_texts(texts, model_name=model_name)

    index = build_faiss_index(embeddings)
    faiss.write_index(index, str(index_path))
    print(f"wrote index: {index_path}")

    metadata = []
    for idx, chunk in enumerate(chunks):
        metadata.append(
            {
                "index_id": idx,
                "chunk_id": chunk["chunk_id"],
                "doc_id": chunk["doc_id"],
                "page": chunk["page"],
                "source_path": chunk["source_path"],
                "strategy": chunk.get("strategy"),
                "chunk_size": chunk.get("chunk_size"),
                "overlap_ratio": chunk.get("overlap_ratio"),
            }
        )

    write_jsonl(metadata, metadata_path)
    print(f"wrote metadata: {metadata_path}")


if __name__ == "__main__":
    chunks_path = Path("data/processed/chunks_512_10.jsonl")
    index_path = Path("data/processed/faiss.index")
    metadata_path = Path("data/processed/chunk_metadata.jsonl")
    model_name = "sentence-transformers/all-MiniLM-L6-v2"

    build_index_from_chunks(
        chunks_path=chunks_path,
        index_path=index_path,
        metadata_path=metadata_path,
        model_name=model_name,
    )

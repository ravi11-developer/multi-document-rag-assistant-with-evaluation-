from pathlib import Path

from src.chunking import chunk_records, log_chunk_stats, read_jsonl, write_jsonl
from src.embeddings import build_index_from_chunks
from src.generation import generate_answer
from src.ingest import ingest_raw_dir, write_jsonl as write_ingest_jsonl
from src.retriever import run_retrieval


def run_pipeline(
    raw_dir: Path,
    work_dir: Path,
    query: str,
    chunk_size: int,
    overlap_ratio: float,
    embed_model: str,
    top_k: int,
) -> str:
    ingested_path = work_dir / "ingested.jsonl"
    chunks_path = work_dir / f"chunks_{chunk_size}_{int(overlap_ratio * 100)}.jsonl"
    index_path = work_dir / "faiss.index"
    metadata_path = work_dir / "chunk_metadata.jsonl"

    print("step 1: ingest")
    records = ingest_raw_dir(raw_dir)
    write_ingest_jsonl(records, ingested_path)
    print(f"records: {len(records)}")

    print("step 2: chunk")
    ingested = read_jsonl(ingested_path)
    chunks = chunk_records(
        ingested,
        chunk_size=chunk_size,
        overlap_ratio=overlap_ratio,
        strategy="overlap",
    )
    log_chunk_stats(chunks)
    write_jsonl(chunks, chunks_path)

    print("step 3: embed + index")
    build_index_from_chunks(
        chunks_path=chunks_path,
        index_path=index_path,
        metadata_path=metadata_path,
        model_name=embed_model,
    )

    print("step 4: retrieve")
    results = run_retrieval(
        query=query,
        index_path=index_path,
        metadata_path=metadata_path,
        model_name=embed_model,
        top_k=top_k,
    )

    print("step 5: generate")
    chunk_map = {chunk["chunk_id"]: chunk["text"] for chunk in chunks}
    contexts = []
    for item in results:
        contexts.append(
            {
                "doc_id": item["doc_id"],
                "page": item["page"],
                "chunk_id": item["chunk_id"],
                "text": chunk_map.get(item["chunk_id"], ""),
            }
        )

    answer = generate_answer(query, contexts)
    return answer

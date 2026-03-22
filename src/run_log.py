from pathlib import Path

from src.logging_utils import now_ms, write_log


def log_run(
    query: str,
    retrieved: list[dict],
    reranked: list[dict],
    answer: str,
    latency_ms: int,
    log_path: Path,
) -> None:
    record = {
        "timestamp_ms": now_ms(),
        "query": query,
        "retrieved": retrieved,
        "reranked": reranked,
        "answer": answer,
        "latency_ms": latency_ms,
    }
    write_log(record, log_path)

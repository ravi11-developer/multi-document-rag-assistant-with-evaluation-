import json
from pathlib import Path


def read_jsonl(path: Path) -> list[dict]:
    records = []
    if not path.exists():
        return records
    with path.open("r", encoding="utf-8") as file_handle:
        for line in file_handle:
            if not line.strip():
                continue
            records.append(json.loads(line))
    return records


def classify_run(run: dict) -> str:
    answer = run.get("answer", "").lower()
    retrieved = run.get("retrieved", [])

    if not retrieved:
        return "retrieval_failure"

    if "do not know" in answer or "not available" in answer:
        return "generation_failure"

    return "ok"


def summarize_failures(runs: list[dict]) -> dict:
    summary = {"retrieval_failure": 0, "generation_failure": 0, "ok": 0}
    for run in runs:
        label = classify_run(run)
        summary[label] += 1
    return summary


def group_failures(runs: list[dict]) -> dict:
    buckets = {"retrieval_failure": [], "generation_failure": [], "ok": []}
    for run in runs:
        label = classify_run(run)
        buckets[label].append(run)
    return buckets

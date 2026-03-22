import json
import time
from pathlib import Path


def now_ms() -> int:
    return int(time.time() * 1000)


def write_log(record: dict, log_path: Path) -> None:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as file_handle:
        file_handle.write(json.dumps(record, ensure_ascii=True) + "\n")

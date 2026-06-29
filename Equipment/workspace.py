import json
from pathlib import Path
from Equipment.config import WORKSPACE_DIR


def read(filename: str) -> dict:
    path = WORKSPACE_DIR / filename
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write(filename: str, data: dict) -> None:
    WORKSPACE_DIR.mkdir(parents=True, exist_ok=True)
    path = WORKSPACE_DIR / filename
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

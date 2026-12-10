#!/usr/bin/env python3
"""Validate and summarize JSON and CSV dataset files in this repository."""

from __future__ import annotations

import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SOURCE_SITE = "https://softplaymap.co.uk/"


def summarize_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        payload = json.load(fh)
    if isinstance(payload, list):
        return {"file": path.name, "format": "json", "records": len(payload)}
    if isinstance(payload, dict):
        return {"file": path.name, "format": "json", "top_level_fields": len(payload)}
    return {"file": path.name, "format": "json", "type": type(payload).__name__}


def summarize_csv(path: Path) -> dict:
    with path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.reader(fh))
    header = rows[0] if rows else []
    data_rows = max(len(rows) - 1, 0)
    return {
        "file": path.name,
        "format": "csv",
        "columns": len(header),
        "rows": data_rows,
    }


def main() -> int:
    if not DATA_DIR.is_dir():
        raise SystemExit(f"Data directory not found: {DATA_DIR}")

    summaries = []
    for path in sorted(DATA_DIR.iterdir()):
        if path.suffix == ".json":
            summaries.append(summarize_json(path))
        elif path.suffix == ".csv":
            summaries.append(summarize_csv(path))

    report = {
        "dataset": "uk-soft-play-centres-open-stats",
        "canonical_reference": SOURCE_SITE,
        "files_checked": len(summaries),
        "files": summaries,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

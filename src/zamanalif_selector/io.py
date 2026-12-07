from __future__ import annotations

import json
from pathlib import Path
from stat import S_IMODE
from tempfile import TemporaryDirectory
from typing import Iterable, Iterator, Mapping, Any


def read_jsonl(path: str | Path) -> Iterator[dict[str, Any]]:
    with Path(path).open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                yield json.loads(line)


def write_jsonl(path: str | Path, rows: Iterable[Mapping[str, Any]]) -> None:
    path = Path(path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not path.is_file():
        raise OSError(f"Cannot atomically replace a non-regular output file: {path}")
    with TemporaryDirectory(dir=path.parent) as staging:
        staged = Path(staging) / "candidates.jsonl"
        with staged.open("w", encoding="utf-8") as handle:
            for row in rows:
                handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True))
                handle.write("\n")
        if path.exists():
            staged.chmod(S_IMODE(path.stat().st_mode))
        staged.replace(path)


def write_json(path: str | Path, data: Mapping[str, Any]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

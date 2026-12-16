"""Freeze IDs against the selected and reserve line order. Never overwrite an ID map."""

from pathlib import Path
import json


def prepare(root):
    rows = []
    for subset, expected in (("selected", 10000), ("reserve", 2000)):
        lines = (root / f"{subset}.jsonl").read_text(encoding="utf8").splitlines()
        if len(lines) != expected:
            raise ValueError(f"{subset}: expected {expected} sentences")
        for line in lines:
            r = json.loads(line)
            rows.append(
                dict(
                    id=f"short_{len(rows) + 1:06}",
                    cyrillic=r["sentence"],
                    bucket=r["bucket"],
                    category=r["category"],
                    subset=subset,
                )
            )
    if len({r["cyrillic"] for r in rows}) != len(rows):
        raise ValueError("Duplicate input")
    dest = root / "inference"
    dest.mkdir(mode=0o700, exist_ok=True)
    with (dest / "input.jsonl").open("x", encoding="utf8") as f:
        for row in rows:
            print(json.dumps(row, ensure_ascii=False), file=f)


if __name__ == "__main__":
    prepare(Path("data/short-v1"))

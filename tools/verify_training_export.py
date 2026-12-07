"""Re-export a temporary SQLite snapshot and compare it with a saved training export."""

import argparse
from contextlib import closing
from itertools import zip_longest
import json
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory

from tatar_preannotator.training_export import export_training_dataset


def _sample_id(line: bytes | None) -> str:
    if line is None:
        return "end of file"
    try:
        record = json.loads(line)
    except ValueError:
        return "invalid JSON"
    if isinstance(record, dict) and isinstance(record.get("id"), str):
        return repr(record["id"])
    return "missing sample ID"


def _manifest_difference(expected, actual, path: str = "manifest") -> str | None:
    if isinstance(expected, dict) and isinstance(actual, dict):
        for key in sorted(expected.keys() | actual.keys()):
            field = f"{path}.{key}"
            if key not in expected or key not in actual:
                return field
            difference = _manifest_difference(expected[key], actual[key], field)
            if difference:
                return difference
    elif type(expected) != type(actual) or expected != actual:
        return path
    return None


def verify(db: Path, baseline: Path, choices: list[str]) -> int:
    manifest = Path(str(baseline) + ".manifest.json")
    expected_manifest = manifest.read_bytes()
    with baseline.open("rb") as expected_rows, TemporaryDirectory() as tmp:
        snapshot = Path(tmp) / "corpus.sqlite"
        with (
            closing(sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)) as source,
            closing(sqlite3.connect(snapshot)) as destination,
        ):
            source.backup(destination)
        export = export_training_dataset(
            snapshot, Path(tmp) / "training.jsonl", choice_overrides=choices, allow_empty=True,
        )
        with export.output_path.open("rb") as actual_rows:
            for number, (expected, actual) in enumerate(zip_longest(expected_rows, actual_rows), 1):
                if expected != actual:
                    raise ValueError(
                        f"JSONL differs at row {number} (baseline {_sample_id(expected)}, "
                        f"export {_sample_id(actual)})"
                    )
        actual_manifest = export.manifest_path.read_bytes()
        if expected_manifest != actual_manifest:
            field = _manifest_difference(json.loads(expected_manifest), json.loads(actual_manifest))
            raise ValueError(f"{field} differs" if field else "manifest serialization differs")
        return export.exported_count


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=Path("data/zamanalif.sqlite"))
    parser.add_argument("--baseline", type=Path, default=Path("data/training.jsonl"))
    parser.add_argument("--choice", action="append", default=[], metavar="RULE=OPTION")
    args = parser.parse_args(argv)
    try:
        count = verify(args.db, args.baseline, args.choice)
    except (OSError, sqlite3.Error, ValueError) as exc:
        print(f"Verification failed: {exc}", file=sys.stderr)
        return 1
    unit = "row" if count == 1 else "rows"
    print(f"Verified {count} {unit}. JSONL and manifest match byte for byte.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

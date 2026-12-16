"""Check downloaded results against both original selector files and the frozen input."""

from collections import Counter
import json
from pathlib import Path
from inference import digest, inspect_prediction, read, save


def verify(root):
    meta = json.loads((root / "manifest.json").read_text())
    progress = json.loads((root / "progress.json").read_text())
    if (
        not progress["finished"]
        or progress["completed"] != progress["total"]
        or progress["total"] != 12000
    ):
        raise ValueError("Incomplete inference")
    if meta["script_sha256"] != digest(Path(__file__).with_name("inference.py")):
        raise ValueError("Inference script mismatch")
    for name in ("input", "predictions", "anomalies"):
        expected = (meta if name == "input" else progress)[name + "_sha256"]
        if digest(root / f"{name}.jsonl") != expected:
            raise ValueError(f"{name} checksum mismatch")
    inputs = read(root / "input.jsonl")
    predictions = read(root / "predictions.jsonl")
    if len(inputs) != 12000 or len(predictions) != progress["predictions"]:
        raise ValueError("Row count mismatch")
    summary = {}
    start = 0
    for subset, size in [("selected", 10000), ("reserve", 2000)]:
        source = read(root.parent / f"{subset}.jsonl")
        if len(source) != size:
            raise ValueError("Selector file changed")
        subset_rows = predictions[start : start + size]
        for i, row in enumerate(source, start):
            src = dict(
                id=f"short_{i + 1:06}",
                cyrillic=row["sentence"],
                bucket=row["bucket"],
                category=row["category"],
                subset=subset,
            )
            pred = predictions[i]
            if (
                inputs[i] != src
                or inspect_prediction(src, pred["raw_prediction"], pred["has_eos"])
                != pred
            ):
                raise ValueError(f"Mismatch at {src['id']}")
        start += size
        summary[subset] = {}
        for bucket in ["all", "1-3", "4-6", "7-10", "11-15", "16-20"]:
            group = [r for r in subset_rows if bucket == "all" or r["bucket"] == bucket]
            summary[subset][bucket] = dict(
                rows=len(group),
                flagged=sum(bool(r["flags"]) for r in group),
                repeated_only=sum(r["flags"] == ["repeated_lines"] for r in group),
                flags=Counter(flag for r in group for flag in r["flags"]),
            )
    anomalies = [r for r in predictions if r["flags"]]
    if (
        len(anomalies) != progress["anomalies"]
        or anomalies != read(root / "anomalies.jsonl")
        or Counter(f for r in anomalies for f in r["flags"]) != progress["flags"]
    ):
        raise ValueError("Anomalies disagree with predictions")
    save(root / "summary.json", json.dumps(summary, indent=2) + "\n")
    for subset, groups in summary.items():
        for bucket, stats in groups.items():
            print(subset, bucket, stats)


if __name__ == "__main__":
    verify(Path("data/short-v1/inference"))

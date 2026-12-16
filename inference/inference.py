"""Resumable offline inference. Run in a separate directory for each input/model."""

import argparse
from collections import Counter
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import time
import unicodedata

ROOT = Path(__file__).resolve().parent
MODEL = Path("/workspace/cyrillic2zamanalif/zamanalif_sentences/best")
GENERATION = dict(max_length=1025, num_beams=1, do_sample=False, use_cache=True)


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def encode(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True) + "\n"


def save(path, text):
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    tmp.replace(path)


def read(path):
    return [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]


def inspect_prediction(row, raw, eos):
    source = row["cyrillic"]
    flags = []
    pred = raw
    lines = raw.splitlines()
    if len(lines) > 1:
        if len(source.splitlines()) == 1 and lines[0].strip() and len(set(lines)) == 1:
            pred = lines[0]
            flags.append("repeated_lines")
        else:
            flags.append("multiline")
    if not eos:
        flags.append("missing_eos")
    if not pred.strip():
        flags.append("empty")
    if "\ufffd" in pred or re.search("[А-Яа-яЁёӘәӨөҮүҖҗҢңҺһ]", pred):
        flags.append("invalid_output")
    if len(pred.split()) != len(source.split()):
        flags.append("word_count")
    if len(pred) > 1.6 * len(source) or len(pred) < 0.6 * len(source):
        flags.append("length")

    def marks(s):
        return "".join(
            c
            for c in s
            if not c.isalpha() and c not in "'’ʼ" and not unicodedata.combining(c)
        )

    if marks(source) != marks(pred):
        flags.append("format")
    if sum(map(str.isupper, source)) != sum(map(str.isupper, pred)):
        flags.append("case_count")
    return dict(row, raw_prediction=raw, prediction=pred, has_eos=eos, flags=flags)


def run(batch_size, demo):
    import torch
    import transformers
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

    rows = read(ROOT / "input.jsonl")
    if len(rows) != 12000 or any(
        r["id"] != f"short_{i:06}" or not r["cyrillic"].strip()
        for i, r in enumerate(rows, 1)
    ):
        raise ValueError("Invalid input or ID sequence")
    ordered = sorted(rows, key=lambda r: len(r["cyrillic"].encode()))
    limit = json.loads((MODEL / "transliteration_settings.json").read_text())[
        "max_source_tokens"
    ]
    if len(ordered[-1]["cyrillic"].encode()) + 1 > limit:
        raise ValueError("ByT5 input exceeds model limit")
    if demo:
        ordered = [rows[i] for i in (0, 1, 2, 3, 4, 10000)]
        batch_size = len(ordered)
    else:
        meta = dict(
            input_sha256=digest(ROOT / "input.jsonl"),
            script_sha256=digest(Path(__file__)),
            model=str(MODEL),
            files={
                p.name: digest(p)
                for p in MODEL.iterdir()
                if p.suffix in (".json", ".safetensors")
            },
            batch_size=batch_size,
            generation=GENERATION,
            torch=torch.__version__,
            transformers=transformers.__version__,
            device=torch.cuda.get_device_name(),
            dtype="float32",
        )
        manifest = ROOT / "manifest.json"
        if manifest.exists() and json.loads(manifest.read_text()) != meta:
            raise ValueError("Run settings changed. Use a separate directory.")
        save(manifest, encode(meta))
        (ROOT / "parts").mkdir(exist_ok=True)
    results = {}
    counts = Counter()
    model = None
    started = time.monotonic()
    generated = 0
    for start in range(0, len(ordered), batch_size):
        batch = ordered[start : start + batch_size]
        part = ROOT / "parts" / f"{start:06}.jsonl"
        if not demo and part.exists():
            out = read(part)
        else:
            if model is None:
                tokenizer = AutoTokenizer.from_pretrained(MODEL, local_files_only=True)
                model = (
                    AutoModelForSeq2SeqLM.from_pretrained(
                        MODEL, local_files_only=True, use_safetensors=True
                    )
                    .to("cuda")
                    .eval()
                )
            data = tokenizer(
                [r["cyrillic"] for r in batch],
                return_tensors="pt",
                padding=True,
                truncation=False,
            ).to("cuda")
            with torch.inference_mode():
                ids = model.generate(**data, **GENERATION).cpu().tolist()
            texts = tokenizer.batch_decode(
                ids, skip_special_tokens=True, clean_up_tokenization_spaces=False
            )
            out = [
                inspect_prediction(r, s, tokenizer.eos_token_id in seq)
                for r, s, seq in zip(batch, texts, ids, strict=True)
            ]
            if demo:
                for r in out:
                    print(
                        r["id"],
                        r["cyrillic"],
                        "→",
                        repr(r["raw_prediction"][:180]),
                        r["flags"],
                    )
                return
            save(part, "".join(map(encode, out)))
            generated += len(out)
        for src, res in zip(batch, out, strict=True):
            if inspect_prediction(src, res["raw_prediction"], res["has_eos"]) != res:
                raise ValueError(f"Bad checkpoint {part}")
            results[src["id"]] = res
            counts.update(res["flags"])
        progress = dict(
            completed=len(results), total=len(rows), flags=counts, finished=False
        )
        save(ROOT / "progress.json", encode(progress))
        print(
            f"{len(results):,}/{len(rows):,}  {generated / max(0.001, time.monotonic() - started):.1f} rows/s  {dict(counts)}",
            flush=True,
        )
    output = [results[r["id"]] for r in rows]
    for name, records in [
        ("predictions", output),
        ("anomalies", [r for r in output if r["flags"]]),
    ]:
        path = ROOT / f"{name}.jsonl"
        save(path, "".join(map(encode, records)))
        progress[name + "_sha256"] = digest(path)
        progress[name] = len(records)
    save(ROOT / "progress.json", encode(dict(progress, finished=True)))
    print("Completed", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-size", type=int, default=128)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    if args.batch_size < 1:
        parser.error("Batch size must be positive")
    with (ROOT / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        run(args.batch_size, args.demo)

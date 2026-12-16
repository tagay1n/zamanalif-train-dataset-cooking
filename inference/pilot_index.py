"""Reconstruct prior form families from the frozen review snapshot."""

import json
from contextlib import closing

from .word_evidence import (
    OUT,
    WORK,
    CorpusResolver,
    check,
    digest,
    historical,
    readonly,
    write_jsonl,
)

PILOT = OUT.parent / "phase5"
INDEX = PILOT / "history.jsonl"


def main():
    info = json.loads((OUT / "snapshot.json").read_text())
    check(info["working_sha256"] == digest(WORK), "Changed snapshot")
    PILOT.mkdir(mode=0o700, exist_ok=True)
    with closing(readonly(WORK)) as db:
        resolver = CorpusResolver(WORK, db, info["policy"])
        evidence, counts = historical(db, resolver, None)
    write_jsonl(INDEX, (dict(word=w, readings=evidence[w]) for w in sorted(evidence)))
    print(len(evidence), counts)


if __name__ == "__main__":
    main()

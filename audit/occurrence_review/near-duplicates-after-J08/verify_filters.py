"""Check the frozen export, approved edits and all duplicate filters without exporting."""

import argparse
import csv
import hashlib
import json
import sqlite3
from dataclasses import astuple

from snapshot import DB, MANIFEST, OUT, inputs, inventory, t
from tatar_preannotator import reviewed_duplicates as rd


def live_pairs(projected):
    policy = json.loads(MANIFEST.read_text())["effective_policy"]
    conn = sqlite3.connect(DB.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    words = t.load_reviewed_words(DB, connection=conn)
    reviews = t.read_contextual_reviews(conn)
    resolutions = t.read_word_decisions(conn)
    t._validate_reviewed_dictionary(words)
    seen, pairs, repeated = set(), {}, []
    for rec in t._read_annotated_records(conn):
        if not rec.tatar or t._excluded_source_layout(rec):
            continue
        sid = rec.sample_id
        out = t._convert_sentence(rec, words, reviews, policy, resolutions)
        assert isinstance(out, t._ConvertedSentence) and not any(astuple(out)[1:]), sid
        t._validate_resolved_sentence(sid, out.text)
        pair = (rec.text, out.text)
        if sid in projected:
            assert projected[sid] == pair, sid
            seen.add(sid)
        if pair in pairs:
            repeated.append((pairs[pair], sid))
        else:
            pairs[pair] = sid
        if len(seen) % 5000 == 0:
            print("Checked", len(seen), flush=True)
    conn.close()
    assert seen == projected.keys() and len(repeated) == 40
    assert [(k, o) for k, o in repeated if o in projected] == [("sent_007074", "sent_016893")]
    return pairs


def records(name):
    with (OUT / name).open(newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def verify(live=False):
    hashes = inputs()
    assert hashes == json.loads((OUT / "verification.json").read_text())["sha256"]
    row, _, projected, changes = inventory()
    pairs = {}
    for sid, pair in projected.items():
        pairs.setdefault(pair, sid)
    assert len(pairs) == 29513
    if live:
        assert list(live_pairs(projected).items()) == list(pairs.items())
    decisions = {}
    for name in ("D1", "D2", "auto"):
        for r in records(name + "-applied.tsv"):
            k, o = r["keep_id"], r["omit_id"]
            assert row[k] == int(r["keep_row"]) and row[o] == int(r["omit_row"])
            assert o not in decisions
            if name == "auto":
                assert rd.variant_digest(projected[k], projected[o]) == r["pair_sha256"]
            decisions[o] = k
    assert len(decisions) == 672 and set(decisions.values()).isdisjoint(decisions)
    removed = rd.reviewed_duplicate_ids(pairs)
    assert removed == decisions.keys()
    kept = {sid: pair for pair, sid in pairs.items() if sid not in removed}
    expected = [(i, p) for i, p in projected.items() if i not in removed | {"sent_016893"}]
    assert list(kept.items()) == expected and len(kept) == 28841
    assert set(decisions.values()) <= kept.keys()
    assert changes.keys() - kept.keys() == {"sent_001059"}
    counterpart = decisions["sent_001059"]
    assert row[counterpart] == 7185 and "general-adyutantlar" in kept[counterpart][1]
    prior = {r["omit_id"] for g in ("D1", "D2") for r in records(g + "-applied.tsv")}
    active = {(r["group"], r["id_a"], r["id_b"]) for r in records("review.tsv")
              if not {r["id_a"], r["id_b"]} & prior}
    reviewed = records("auto-comparisons.tsv")
    assert len(active) == len(reviewed) == 1158
    for r in reviewed:
        a, b = r["id_a"], r["id_b"]
        active.remove((r["group"], a, b))
        k, l = decisions.get(a, a), decisions.get(b, b)
        assert (k, l) == (r["survivor_id_a"], r["survivor_id_b"])
        assert k in kept and l in kept and r["decision"] == ("same" if k == l else "distinct")
    assert not active and inputs() == hashes
    # Match the exporter's line serialization in memory for the next release check.
    digest = hashlib.sha256()
    for sid, (source, target) in kept.items():
        obj = {"id": sid, "cyrillic": source, "zamanalif": target}
        digest.update((json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n").encode())
    print("Projected rows", len(kept), "SHA-256", digest.hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="also reconvert every eligible SQLite record")
    verify(parser.parse_args().live)

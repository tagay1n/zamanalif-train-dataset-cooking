"""Apply a fingerprinted batch of reviewed spellings in one SQLite transaction."""

from contextlib import closing
from datetime import datetime, timezone
import hashlib
import json
import sqlite3

from tatar_preannotator.word_export import normalize_word


def apply_review_changes(path, update_spelling, expected_sha256, *, update_evidence=None):
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("begin immediate")
        batch = []
        queries = {
            "reviewed_words": "select normalized_word, zamanalif_dsl from reviewed_words order by normalized_word",
            "contextual_reviews": """select sample_id, token_index, normalized_word, zamanalif_dsl
                                     from contextual_reviews order by sample_id, token_index""",
        }
        for table, query in queries.items():
            for row in db.execute(query):
                word, before = row[-2:]
                after = update_spelling(word, before)
                if after != before:
                    batch.append((table, *row, after))
        if update_evidence is not None:
            update_evidence(db)
        if not batch:
            return 0
        signature = hashlib.sha256(json.dumps(batch, ensure_ascii=False).encode()).hexdigest()
        if signature != expected_sha256:
            raise ValueError("Stored reviews differ from the approved batch. No changes were applied.")
        now = datetime.now(timezone.utc).isoformat()
        for table, *fields in batch:
            if table == "reviewed_words":
                word, before, after = fields
                result = db.execute("""update reviewed_words set zamanalif_dsl=?, updated_at=?
                    where normalized_word=? and zamanalif_dsl=?""", (after, now, word, before))
            else:
                sample, token, word, before, after = fields
                result = db.execute("""update contextual_reviews set zamanalif_dsl=?, updated_at=?
                    where sample_id=? and token_index=? and normalized_word=? and zamanalif_dsl=?""",
                    (after, now, sample, token, word, before))
            if result.rowcount != 1:
                raise ValueError("Could not locate the reviewed annotation.")
        return len(batch)


def add_native_word_reviews(path, reviewed_forms):
    """Store exact spellings after verifying each source token and its native label."""
    return add_word_reviews(path, reviewed_forms, origin="N")


def add_word_reviews(path, reviewed_forms, *, origin):
    """Check the labeled source occurrence before inserting each word review."""
    return store_word_reviews(path, (
        (sample, index, source, origin, None, spelling)
        for sample, index, source, spelling in reviewed_forms
    ))


def store_word_reviews(path, reviewed_forms, *, contextual_reviews=(), superseded_derivations=()):
    """Apply reviewed word spellings if each token and its previous review match."""
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("begin immediate")
        now = datetime.now(timezone.utc).isoformat()
        changed = 0
        for sample, index, source, origin, before, spelling in reviewed_forms:
            row = db.execute(
                "select tokens_json from preannotation_state where sample_id=?", (sample,)
            ).fetchone()
            tokens = json.loads(row[0]) if row else []
            if index >= len(tokens) or (tokens[index].get("text"), tokens[index].get("label")) != (source, origin):
                raise ValueError(f"Expected {source} at {sample}, token {index}.")

            word = normalize_word(source)
            existing = db.execute(
                "select zamanalif_dsl, origin from reviewed_words where normalized_word=?", (word,)
            ).fetchone()
            if existing == (spelling, origin):
                continue
            if before is None and existing is None:
                db.execute(
                    "insert into reviewed_words (normalized_word, zamanalif_dsl, origin, updated_at) "
                    "values (?, ?, ?, ?)", (word, spelling, origin, now),
                )
            elif before is not None and existing == (before, origin):
                db.execute(
                    "update reviewed_words set zamanalif_dsl=?, updated_at=? where normalized_word=?",
                    (spelling, now, word),
                )
            else:
                raise ValueError(f"Conflicting word review for {word}.")
            changed += 1
        for sample, index, word, old_origin, before, origin, spelling in contextual_reviews:
            key = (sample, index, word)
            existing = db.execute(
                "select origin, zamanalif_dsl from contextual_reviews "
                "where sample_id=? and token_index=? and normalized_word=?", key,
            ).fetchone()
            if existing == (origin, spelling):
                continue
            if existing is None and before is None:
                row = db.execute(
                    "select tokens_json from preannotation_state where sample_id=?", (sample,)
                ).fetchone()
                tokens = json.loads(row[0]) if row else []
                token = tokens[index] if 0 <= index < len(tokens) else None
                if token is None or (normalize_word(token["text"]), token["label"]) != (word, old_origin):
                    raise ValueError(f"Expected {word} at {sample}, token {index}.")
                db.execute(
                    """insert into contextual_reviews
                       (sample_id, token_index, normalized_word, origin, zamanalif_dsl, updated_at)
                       values (?, ?, ?, ?, ?, ?)""",
                    (*key, origin, spelling, now),
                )
                changed += 1
                continue
            if existing != (old_origin, before):
                raise ValueError(f"Conflicting contextual review for {word} at {sample}, token {index}.")
            db.execute(
                "update contextual_reviews set origin=?, zamanalif_dsl=?, updated_at=? "
                "where sample_id=? and token_index=? and normalized_word=?",
                (origin, spelling, now, *key),
            )
            changed += 1
        for word, source in superseded_derivations:
            previous = db.execute(
                "select source_word from reviewed_word_derivations where normalized_word=?", (word,)
            ).fetchone()
            if previous is None:
                continue
            if previous != (source,):
                raise ValueError(f"Conflicting family derivation for {word}.")
            db.execute("delete from reviewed_word_derivations where normalized_word=?", (word,))
        return changed

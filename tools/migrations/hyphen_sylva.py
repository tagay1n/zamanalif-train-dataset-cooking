"""Record the loanword reading of the Komi-Permyak river name Сылва."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
import sqlite3


def apply(path: Path) -> int:
    word = "сылва"
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("begin immediate")
        review = db.execute(
            "select origin, zamanalif_dsl from reviewed_words where normalized_word=?", (word,)
        ).fetchone()
        resolution = db.execute(
            "select decision from word_resolutions where normalized_word=?", (word,)
        ).fetchone()
        if review == ("RL", "sılva") and resolution == ("RL",):
            return 0
        if review != ("N", "sılwa") or resolution != ("N",):
            raise ValueError("Unexpected review or origin decision for Сылва.")
        now = datetime.now(timezone.utc).isoformat()
        db.execute(
            "update reviewed_words set origin='RL', zamanalif_dsl='sılva', updated_at=? where normalized_word=?",
            (now, word),
        )
        db.execute(
            "update word_resolutions set decision='RL', updated_at=? where normalized_word=?",
            (now, word),
        )
        return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} reviewed words.")

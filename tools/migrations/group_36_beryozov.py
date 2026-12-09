"""Update the reviewed Берёзов- names in the Group 35 database."""

import argparse
from datetime import datetime, timezone
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "b3cd52deb9492f9dee96be247ee20ea672747cfa23d09d8b55fb423ae40628c4"


REVIEWED_FORMS = {
    ("березовая", "berezovaya"): "beryozovaya",
    ("березовканы", "berezovkanı"): "beryozovkanı",
    ("березовские", "berezovskie"): "beryozovskie",
    ("березовскийдан", "berezovskiydan"): "beryozovskiydan",
    ("березовый", "berezovıy"): "beryozovıy",
}


def corrected_spelling(word, before):
    return REVIEWED_FORMS.get((word, before), before)


def update_company_variant(db):
    db.execute(
        """update reviewed_word_variants set zamanalif = ?, updated_at = ?
           where normalized_word = ? and position = 0 and zamanalif = ?""",
        ("beryozovskie", datetime.now(timezone.utc).isoformat(), "березовские", "berezovskie"),
    )


def apply(path):
    return apply_review_changes(
        path, corrected_spelling, BATCH_SHA256, update_evidence=update_company_variant
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

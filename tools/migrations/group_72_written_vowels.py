"""Preserve written а in the reviewed сәгать and сәнгать forms."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "064c61dd7123075cfc6ebe4ef7f2cc88cbcada503716121665ca35ccaaff026d"

REVIEWED_WORDS = {
    "декоратив-сәнгать", "киловатт-сәгать", "музыка-сәнгать", "сәгатькәчә",
    "сәнгать-эстетика", "сәнгатьлелек-художестволылык",
}


def corrected_spelling(word, before):
    if word in REVIEWED_WORDS:
        return before.replace("ğät", "ğat", 1)
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

"""Update the reviewed Пугачёв and Чебышёв spellings in the Group 27 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "e1f339d6cd19ea9821de1d23d0e368d597da433687bbe82df0ed84a2e27d195d"


REVIEWED_FORMS = {
    ("пугачев", "pugaçev"): "pugaçov",
    ("пугачев", "pugaçyov"): "pugaçov",
    ("пугачева", "pugaçyova"): "pugaçova",
    ("пугачевның", "pugaçyovnıñ"): "pugaçovnıñ",
    ("чебышев", "çebışyov"): "çebışov",
}


def corrected_spelling(word, before):
    return REVIEWED_FORMS.get((word, before), before)


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

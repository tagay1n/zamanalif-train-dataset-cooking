"""Apply the approved льо and ньо spellings to the Group 4 SQLite release."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "736521f58e7106aaa2ea0420487070230338ce1944ec285babeff5f0e066951d"
STEMS = {
    "батальон": "batalʼyon",
    "гильотин": "gilʼyotin",
    "компаньон": "kompanʼyon",
    "павильон": "pavilʼyon",
    "почтальон": "poçtalʼyon",
}


def corrected_spelling(word, before):
    for source, target in STEMS.items():
        if word.startswith(source) and before.startswith(target):
            return before.replace("ʼyo", "ʼo", 1)
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

"""Apply the approved юл compound spellings in Group 52."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "6f3f6852aaf1b7ce8a9ab235bcc9e59ab55745ee77b6260d09fe809d043d5d4e"

REVIEWED_FORMS = {
    ("юл-тәкъдирләре", "yül-täqdirläre"): "yul-täqdirläre",
    ("юл-төзелеш", "yül-tözeleş"): "yul-tözeleş",
}


def corrected_spelling(word, before):
    return REVIEWED_FORMS.get((word, before), before)


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

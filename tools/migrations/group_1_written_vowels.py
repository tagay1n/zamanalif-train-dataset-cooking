"""Apply the approved written-vowel reviews to a copy of the pre-audit SQLite release."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

# normalized source stem, previously reviewed spelling, approved spelling
STEMS = (
    ("кәгаз", "qäğäz", "qäğaz"),
    ("кагаз", "qäğäz", "qağaz"),
    ("кагәз", "qäğäz", "qağäz"),
    ("фигыл", "fiğel", "fiğıl"),
    ("шигыр", "şiğer", "şiğır"),
    ("мәшгул", "mäşğül", "mäşğul"),
)
BATCH_SHA256 = "fbbe5f4cef3390f7ed46dd0cf11089fac4c8417b5a12b5678d0872353053aa9a"


def corrected_spelling(word, before):
    after = before
    for source, old, new in STEMS:
        if source in word:
            after = after.replace(old, new)
    return after


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

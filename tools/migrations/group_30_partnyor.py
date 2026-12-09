"""Update the reviewed партнёр forms in the Group 29 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "89e62e0c8c6ede3e0d704b2153c3e06b181dfba80d50b91233f5a5a9cfa5b1a5"


def corrected_spelling(word, before):
    if word.startswith("партнер") and before.startswith("partner"):
        return "partnyor" + before[len("partner"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

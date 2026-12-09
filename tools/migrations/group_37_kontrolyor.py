"""Update the reviewed контролёр inflections in the Group 36 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "8e79fe4716b2b903b2411842c7f16bc5c46aae4ac810648afb4560a10d5d6f5e"


def corrected_spelling(word, before):
    if word.startswith("контролер") and before.startswith("kontroler"):
        return "kontrolyor" + before[len("kontroler"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

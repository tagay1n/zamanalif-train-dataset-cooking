"""Update the reviewed Хрущев spellings in the Group 26 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "8ea35f8d4cc82736e43c1eff6b10c4706d1d7751bb80064e36dcbcd8af12f3ea"


def corrected_spelling(word, before):
    if word in {"хрущев", "хрущевка", "хрущевны", "хрущевның"}:
        for stem in ("xruşçev", "xruşçyov"):
            if before.startswith(stem):
                return "xruşçov" + before[len(stem):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

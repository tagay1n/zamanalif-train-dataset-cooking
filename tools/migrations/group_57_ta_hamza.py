"""Store the Group 57 hamza spellings for тәәссер and тәәссеф."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import add_native_word_reviews
else:
    from _review_batch import add_native_word_reviews


# Each exact word form has an approved native occurrence in the corpus.
REVIEWED_FORMS = (
    ("sent_000095", 16, "Тәәссер", "täʼässer"),
    ("sent_020486", 38, "тәәссерләрен", "täʼässerlären"),
    ("sent_000454", 36, "тәәссеф", "täʼässef"),
)


def apply(path):
    return add_native_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Added {apply(parser.parse_args().database)} word reviews.")

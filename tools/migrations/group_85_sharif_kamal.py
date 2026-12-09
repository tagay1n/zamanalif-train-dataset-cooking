"""Record the possessive form of the writer Şärif Qamal’s surname."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


def apply(path):
    return store_word_reviews(
        path, (),
        contextual_reviews=(("sent_000907", 25, "камалы", "N", None, "N", "Qamalı"),),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} contextual reviews.")

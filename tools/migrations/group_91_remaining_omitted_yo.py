"""Restore reviewed omitted ё readings in five specific occurrences."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


def apply(path):
    return store_word_reviews(
        path, (),
        contextual_reviews=(
            ("sent_004814", 26, "шахтер", "RL", None, "RL", "Şaxtyor"),
            ("sent_012025", 32, "слет", "RL", None, "RL", "slyot"),
            ("sent_014700", 33, "алешин", "RL", None, "RL", "Alyoşin"),
            ("sent_017347", 36, "алена", "RL", None, "RL", "Alyona"),
            ("sent_017385", 2, "шахтер", "RL", None, "RL", "Şaxtyor"),
        ),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} contextual reviews.")

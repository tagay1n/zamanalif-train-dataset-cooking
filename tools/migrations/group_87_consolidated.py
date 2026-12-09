"""Record approved readings of place names, people and the agricultural marker."""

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
            ("sent_000216", 28, "чернышев", "U", None, "RL", "Çernışov"),
            ("sent_000489", 12, "березово", "RL", None, "RL", "Beryozovo"),
            ("sent_000489", 32, "березово", "RL", None, "RL", "Beryozovo"),
            ("sent_000763", 27, "мощеное", "RL", None, "RL", "MOŞÇONOYE"),
            ("sent_000892", 27, "аксеновның", "RL", None, "RL", "Aksyonovnıñ"),
            ("sent_002371", 15, "левен", "U", None, "RL", "Lyoven"),
            ("sent_002371", 18, "левен", "U", None, "RL", "Lyoven"),
            ("sent_003560", 15, "де-костерның", "RL", None, "RL", "de-Kosternıñ"),
            ("sent_006113", 23, "березнеговатое", "RL", None, "RL", "Bereznegovatoye"),
            ("sent_006629", 29, "петр", "RL", None, "RL", "Pyotr"),
            ("sent_007266", 11, "царев", "RL", None, "RL", "Tsaryov"),
            ("sent_007929", 33, "маркерлар", "RL", None, "RL", "markyorlar"),
            ("sent_009342", 14, "репьевка", "RL", None, "RL", "Repyovka"),
            ("sent_009342", 30, "репьевка", "RL", None, "RL", "Repyovka"),
            ("sent_012011", 15, "мельников-печерский", "RL", None, "RL", "Melʼnikov-Peçorskiy"),
            ("sent_016035", 8, "чертово", "RL", None, "RL", "Çortovo"),
            ("sent_016968", 22, "соленоены", "RL", None, "RL", "SOLYONOYENI"),
            ("sent_019842", 18, "репьевка", "RL", None, "RL", "Repyovka"),
            ("sent_019842", 30, "репьевка", "RL", None, "RL", "Repyovka"),
            ("sent_020582", 30, "мельников-печерский", "RL", None, "RL", "Melʼnikov-Peçorskiy"),
            ("sent_024356", 8, "чертово", "RL", None, "RL", "Çortovo"),
            ("sent_026879", 8, "чертово", "RL", None, "RL", "Çortovo"),
        ),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} contextual reviews.")

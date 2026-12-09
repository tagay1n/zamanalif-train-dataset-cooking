"""Store the Group 59 spellings of loanwords ending in г."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# The previous spelling is None for words previously converted automatically.
REVIEWED_FORMS = (
    ("sent_002966", 9, "диалог-аңлатмалар", "U", "dialoğ-añlatmalar", "dialog-añlatmalar"),
    ("sent_013927", 20, "диалогын", "RL", None, "dialogın"),
    ("sent_019583", 20, "лизингын", "RL", None, "lizingın"),
    ("sent_009423", 27, "мониторингын", "RL", None, "monitoringın"),
    ("sent_009885", 33, "монологын", "RL", None, "monologın"),
    ("sent_003549", 31, "предлогын", "RL", None, "predlogın"),
    ("sent_011682", 15, "рейтингын", "RL", None, "reytingın"),
    ("sent_005677", 12, "табиб-стоматологын", "U", None, "tabib-stomatologın"),
    ("sent_026900", 8, "тюркологын", "RL", "tyurkoloğın", "tyurkologın"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")

"""Apply the approved фюрер, якут and монгол family readings."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


WORD_REVIEWS = (
    ("sent_000300", 12, "обер-группен-фюрерларның", "RL", "ober-gruppen-fyürerlarnıñ", "ober-gruppen-fyurerlarnıñ"),
    ("sent_000300", 13, "бригаден-фюрерларның", "RL", "brigaden-fyürerlarnıñ", "brigaden-fyurerlarnıñ"),
    ("sent_008088", 6, "монголларгача", "RL", "mongollarğaça", "monğollarğaça"),
    ("sent_008598", 36, "җәүһәр-якутлардан", "N", "cäwhär-yaqutlardan", "cäwhär-yakutlardan"),
    ("sent_013247", 18, "су-монгол", "N", "su-mongol", "su-monğol"),
    ("sent_017178", 0, "Бурят-Монголиянең", "RL", None, "buryat-mongoliäneñ"),
    ("sent_017178", 14, "бурят-монгол", "RL", "buryat-mongol", "buryat-monğol"),
    ("sent_024957", 13, "татар-монголлар", "N", "tatar-mongollar", "tatar-monğollar"),
)

# The geographer's personal name shares its Cyrillic spelling with the gemstone.
CONTEXTUAL_REVIEWS = (
    ("sent_001032", 0, "якут", "N", None, "N", "Yaqut"),
)


def apply(path):
    return store_word_reviews(path, WORD_REVIEWS, contextual_reviews=CONTEXTUAL_REVIEWS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} reviews.")

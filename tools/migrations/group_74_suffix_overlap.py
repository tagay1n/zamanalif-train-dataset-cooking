"""Store the approved §65 suffix spellings in borrowed names and printed variants."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# Each stored review is checked against its previous whole-token spelling.
REVIEWED_FORMS = (
    ("sent_015333", 27, "авиатраспортта", "RL", "aviatrasportta", "aviatrasporta"),
    ("sent_003486", 34, "Бернштейннар", "RL", None, "bernşteynar"),
    ("sent_013302", 14, "Бернштейнның", "RL", None, "bernşteynıñ"),
    ("sent_003332", 12, "Бресттан", "RL", None, "brestan"),
    ("sent_001676", 7, "Будапештта", "RL", None, "budapeşta"),
    ("sent_018156", 2, "Будапешттагы", "U", None, "budapeştağı"),
    ("sent_001247", 4, "Будапешттан", "RL", None, "budapeştan"),
    ("sent_007474", 38, "Бухарестта", "RL", None, "buxaresta"),
    ("sent_004081", 25, "Валленштейнның", "RL", "vallenşteynnıñ", "vallenşteynıñ"),
    ("sent_001611", 38, "Вернның", "RL", "vernnıñ", "vernıñ"),
    ("sent_004913", 26, "Гогенцоллерннар", "RL", "gogentsollernnar", "gogentsollernar"),
    ("sent_019134", 0, "Дербентта", "N", None, "derbenta"),
    ("sent_001880", 14, "Златоустта", "RL", None, "zlatousta"),
    ("sent_002566", 13, "Кронштадттагы", "RL", "kronştadttağı", "kronştadtağı"),
    ("sent_004379", 15, "Кронштадттан", "RL", "kronştadttan", "kronştadtan"),
    ("sent_016436", 34, "пуктта", "RL", "puktta", "pukta"),
    ("sent_013799", 3, "Рейнның", "RL", None, "reynıñ"),
    ("sent_010264", 6, "таксттагы", "RL", "taksttağı", "takstağı"),
    ("sent_000364", 1, "Ташкентта", "N", None, "taşkenta"),
    ("sent_001252", 20, "Ташкенттагы", "N", None, "taşkentağı"),
    ("sent_008302", 10, "Ташкенттан", "N", None, "taşkentan"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")

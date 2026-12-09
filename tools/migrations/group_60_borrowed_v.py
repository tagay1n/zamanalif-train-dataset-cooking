"""Store the Group 60 borrowed в spellings in hyphenated compounds."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# The previous spelling is None for words previously converted automatically.
REVIEWED_FORMS = (
    ("sent_005299", 36, "бизнес-фестивальләр", "RL", None, "biznes-festivalʼlär"),
    ("sent_018688", 31, "державаның-СССР", "RL", None, "derjavanıñ-sssr"),
    ("sent_005664", 0, "Очучы-штурмовикларның", "U", None, "oçuçı-şturmoviklarnıñ"),
    ("sent_008999", 1, "радио-телевидениедә", "RL", None, "radio-televideniedä"),
    ("sent_015821", 5, "радио-телевидениенең", "RL", None, "radio-televidenieneñ"),
    ("sent_005574", 13, "социал-шовинизмның", "RL", None, "sotsial-şovinizmnıñ"),
    ("sent_003415", 25, "социал-шовинистларының", "RL", None, "sotsial-şovinistlarınıñ"),
    ("sent_005173", 10, "табиб-терапевтларының", "U", None, "tabib-terapevtlarınıñ"),
    ("sent_001518", 14, "Чех-Словакиядә", "RL", None, "çex-slovakiädä"),
    ("sent_000827", 2, "Чех-Словакиядән", "RL", None, "çex-slovakiädän"),
    ("sent_011910", 26, "Чех-Словакиянең", "RL", None, "çex-slovakiäneñ"),
    ("sent_024321", 38, "Чехо-Словакиягә", "RL", None, "çexo-slovakiägä"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")

"""Store the Group 66 back-vowel verbal and locative suffix spellings."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# Each stored review is checked against its previous whole-token spelling.
REVIEWED_FORMS = (
    ("sent_001832", 8, "ачылгач", "U", "açılgaç", "açılğaç"),
    ("sent_018587", 4, "демонтажлаганнан", "RL", "demontajlagannan", "demontajlağannan"),
    ("sent_011841", 25, "заводындагыга", "RL", "zavodındagığa", "zavodındağığa"),
    ("sent_011889", 21, "пландагыдан", "RL", "plandagıdan", "plandağıdan"),
    ("sent_016033", 33, "планлаштырганда", "RL", "planlaştırganda", "planlaştırğanda"),
    ("sent_005921", 23, "флоттагы", "RL", "flottagı", "flottağı"),
    ("sent_008125", 4, "формалаштырганда", "RL", "formalaştırganda", "formalaştırğanda"),
    ("sent_016798", 23, "характерлаганда", "RL", "xarakterlaganda", "xarakterlağanda"),
    ("sent_002604", 0, "Цехтагы", "RL", "sextagı", "sextağı"),
    ("sent_018157", 10, "штаттагы", "RL", "ştattagı", "ştattağı"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")

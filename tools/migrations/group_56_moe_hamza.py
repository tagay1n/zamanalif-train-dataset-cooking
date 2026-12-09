"""Store the Group 56 hamza spellings for the reviewed мөә- loans."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import add_native_word_reviews
else:
    from _review_batch import add_native_word_reviews


# Each exact word form has an approved native occurrence in the corpus.
REVIEWED_FORMS = (
    ("sent_001115", 4, "мөәззине", "möʼäzzine"),
    ("sent_001913", 14, "мөәзин", "möʼäzin"),
    ("sent_006752", 6, "мөәзиннәр", "möʼäzinnär"),
    ("sent_021680", 34, "мөәзиннәрнең", "möʼäzinnärneñ"),
    ("sent_006548", 20, "мөәккәд", "möʼäkkäd"),
    ("sent_001804", 7, "мөәннәс", "möʼännäs"),
    ("sent_000398", 22, "мөәррих", "möʼärrix"),
    ("sent_005910", 23, "мөәррихләр", "möʼärrixlär"),
    ("sent_022601", 20, "мөәррихләрендә", "möʼärrixlärendä"),
    ("sent_006548", 9, "мөәссәсә", "möʼässäsä"),
    ("sent_004604", 34, "мөәссәсәләр", "möʼässäsälär"),
    ("sent_006260", 47, "мөәссәсәләрендә", "möʼässäsälärendä"),
)


def apply(path):
    return add_native_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Added {apply(parser.parse_args().database)} word reviews.")

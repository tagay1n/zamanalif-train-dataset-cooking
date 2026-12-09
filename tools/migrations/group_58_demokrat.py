"""Store the Group 58 compound spellings with the borrowed демократ- stem."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import add_word_reviews
else:
    from _review_batch import add_word_reviews


# Each exact word form has an approved loanword occurrence in the corpus.
REVIEWED_FORMS = (
    ("sent_010612", 9, "социал-демократизмның", "sotsial-demokratizmnıñ"),
    ("sent_019701", 17, "социал-демократиядә", "sotsial-demokratiädä"),
    ("sent_007901", 28, "социал-демократиядән", "sotsial-demokratiädän"),
    ("sent_000263", 19, "социал-демократиянең", "sotsial-demokratiäneñ"),
    ("sent_009128", 36, "социал-демократиясендә", "sotsial-demokratiäsendä"),
    ("sent_002907", 4, "социал-демократиясендәге", "sotsial-demokratiäsendäge"),
    ("sent_000176", 9, "социал-демократиясенең", "sotsial-demokratiäseneñ"),
    ("sent_008181", 9, "социал-демократиясеннән", "sotsial-demokratiäsennän"),
    ("sent_001128", 25, "социал-демократларның", "sotsial-demokratlarnıñ"),
    ("sent_002194", 17, "социал-демократларының", "sotsial-demokratlarınıñ"),
    ("sent_012347", 22, "co-циал-демократиянең", "tsial-demokratiäneñ"),
)


def apply(path):
    return add_word_reviews(path, REVIEWED_FORMS, origin="RL")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Added {apply(parser.parse_args().database)} word reviews.")

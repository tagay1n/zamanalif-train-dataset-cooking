"""Update the reviewed name spellings in the Group 8 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "872c6fa719778b897e7f453502f8307191bcead6576014f96dc7bcd940b9d172"
SPELLINGS = {
    "бьярмияне": ("biarmiane", "byarmiäne"),
    "бьярмиянеке": ("biarmianeke", "byarmiäneke"),
    "бьярмланд": ("bjarmaland", "byarmland"),
    "голль": ("goll", "gollʼ"),
    "голльга": ("gollğa", "gollʼğa"),
    "даниял": ("daniyäl", "daniäl"),
    "елаур": ("yılaur", "yelaur"),
    "эйзенхауэр": ("eisenhower", "eyzenxauer"),
    "эйзенхауэрны": ("EISENHOWERNI", "EYZENXAUERNI"),
    "эйзенхауэрның": ("eisenhowernıñ", "eyzenxauernıñ"),
    "яушев": ("yawşev", "yauşev"),
    "яушевлар": ("yawşevlar", "yauşevlar"),
    "яушевлардан": ("yawşevlardan", "yauşevlardan"),
    "яушевларның": ("yawşevlarnıñ", "yauşevlarnıñ"),
    "яушевләр": ("yawşevlär", "yauşevlär"),
    "яушевләрнең": ("yawşevlärneñ", "yauşevlärneñ"),
}


def corrected_spelling(word, before):
    change = SPELLINGS.get(word)
    return change[1] if change and change[0] == before else before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

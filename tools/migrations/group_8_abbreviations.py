"""Update the reviewed abbreviation spellings in the Group 7 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "0bd04593cd07e495f940ef33590f13d10dfaf8165dd59f06c83d43932e1a923b"
# ЮХИДИ already has the reviewed spelling in SQLite. Its change is in case rendering.
SPELLINGS = {
    "егиссо": ("EGISSO", "YEGİSSO"),
    "егиссога": ("EGISSOğa", "YEGİSSOğa"),
    "таба-егиссо": ("taba-EGISSO", "taba-YEGİSSO"),
    "егрип": ("EGRIP", "YEGRİP"),
    "егрипка": ("EGRIPqa", "YEGRİPqa"),
    "егриптан": ("EGRIPtan", "YEGRİPtan"),
    "елаз": ("elaz", "YelAZ"),
    "елазның": ("elaznıñ", "YelAZnıñ"),
    "юнеско": ("UNESCO", "YuNESKO"),
    "юнесконың": ("UNESCOnıñ", "YuNESKOnıñ"),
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

"""Apply the approved §58 dative suffixes to the Group 3 SQLite release."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "f28981be5dc8c3678750eb80bb5c22a8a8023b57f50b3deedb27ca2cafbba1d8"

REVIEWED_STEMS = frozenset(
    "банк бланк блок большевик брак график гротеск диалог диск допинг залог заправщик "
    "зоотехник извозчик кролик крыжовник кубок кулак лизинг лозунг митинг мошенник "
    "наводчик налог округ отпуск оттенок патронник педагог подписчик полк полковник "
    "приемник работник рейхстаг ростовщик срок станок стерлинг субботник танк тупик "
    "участок хирург чиновник".split()
)


def corrected_spelling(word, before):
    # The approved cases use a final dative, including in hyphenated compounds.
    component = word.rsplit("-", 1)[-1]
    if component.endswith("ка") and component[:-2] in REVIEWED_STEMS and before.endswith(("kqa", "gqa")):
        return before[:-2] + "ka"
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

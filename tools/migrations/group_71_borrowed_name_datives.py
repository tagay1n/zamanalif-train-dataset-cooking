"""Apply Group 71 dative -ka in borrowed names and shortened words."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "25cab387d2f015deb66d055ad32629709cb38f776f78d990c4d4792fe23a1bbe"

REVIEWED_WORDS = frozenset(
    "бранденбургка брянскка владивостокка вюртембергка даницгка екатеринбургка ермакка "
    "кенигсбергка колчакка леонбергка люксембургка наркомзагка нью-йоркка оренбургка "
    "петербургка петрбургка райкка санкт-петербургка татфакка фликка школьникка".split()
)


def corrected_spelling(word, before):
    if word in REVIEWED_WORDS and before.endswith(("kqa", "gqa")):
        return before[:-2] + "ka"
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")

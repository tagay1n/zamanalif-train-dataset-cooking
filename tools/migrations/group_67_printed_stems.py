"""Apply the five Group 67 stem spellings printed in the reference guide."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes


REVIEWED_FORMS = {
    "камзул": ("qamzul", "kamzul"),
    "камзуллар": ("qamzullar", "kamzullar"),
    "камзулы": ("qamzulı", "kamzulı"),
    "карават": ("qarawat", "karawat"),
    "караватлар": ("qarawatlar", "karawatlar"),
    "караватны": ("qarawatnı", "karawatnı"),
    "караватның": ("qarawatnıñ", "karawatnıñ"),
    "караватта": ("qarawatta", "karawatta"),
    "караватына": ("qarawatına", "karawatına"),
    "кораб": ("qorab", "korab"),
    "корабла-рын": ("qorabla-rın", "korabla-rın"),
    "кораблар": ("qorablar", "korablar"),
    "корабларын": ("qorabların", "korabların"),
    "корабларына": ("qorablarına", "korablarına"),
    "корабны": ("qorabnı", "korabnı"),
    "корабын": ("qorabın", "korabın"),
    "мияубикә": ("miyäwbikä", "miyawbikä"),
    "якшәмбе": ("yäqşämbe", "yäkşämbe"),
    "якшәмбе-ял": ("yäqşämbe-yal", "yäkşämbe-yal"),
    "якшәмбедән": ("yäqşämbedän", "yäkşämbedän"),
    "якшәмбесе": ("yäqşämbese", "yäkşämbese"),
    "якшәмбесенә": ("yäqşämbesenä", "yäkşämbesenä"),
}


def update_spelling(word, before):
    review = REVIEWED_FORMS.get(word)
    return review[1] if review and before == review[0] else before


def apply(path):
    return apply_review_changes(
        path, update_spelling,
        "4b380435bfebfc52a586a47be46b08c68672cf7cc641d117a67b120ab7304b38",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")

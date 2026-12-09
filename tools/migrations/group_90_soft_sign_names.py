"""Apply reviewed separating signs in seven borrowed names."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes


REVIEWED_SPELLINGS = {
    ("аргуэльес", "arguelyes"): "arguelʼyes",
    ("вильям", "vilyam"): "vilʼyam",
    ("евсеньев", "yevsenyev"): "yevsenʼyev",
    ("ельяново", "yelyanovo"): "yelʼyanovo",
    ("ильеус", "İlyeus"): "İlʼyeus",
    ("ланья", "lanya"): "lanʼya",
    ("падилья", "padilya"): "padilʼya",
}


def apply(path):
    return apply_review_changes(
        path,
        lambda word, before: REVIEWED_SPELLINGS.get((word, before), before),
        "bd91efde5e3ba857d0327b9524204b03ba331c7669ecf4e8389a55a48df4bca8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} stored reviews.")

"""Restore reviewed omitted ё readings in twenty specific occurrences."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


def apply(path):
    return store_word_reviews(
        path, (),
        contextual_reviews=(
            ("sent_000838", 11, "левен", "RL", None, "RL", "LYOVEN"),
            ("sent_002092", 0, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
            ("sent_002092", 13, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
            ("sent_002092", 19, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
            ("sent_002092", 33, "черемуха", "RL", None, "RL", "Çeryomuxa"),
            ("sent_002579", 25, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
            ("sent_007459", 39, "алена", "RL", None, "RL", "Alyona"),
            ("sent_007725", 19, "маркерлау", "RL", None, "RL", "markyorlaw"),
            ("sent_009602", 17, "шлемин", "RL", None, "RL", "ŞLYOMİN"),
            ("sent_010817", 4, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
            ("sent_011271", 13, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
            ("sent_011271", 41, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
            ("sent_012654", 6, "черемухо", "RL", None, "RL", "Çeryomuxo"),
            ("sent_018192", 10, "приозерная", "RL", None, "RL", "Priozyornaya"),
            ("sent_022503", 24, "артемов", "RL", None, "RL", "Artyomov"),
            ("sent_025472", 0, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
            ("sent_026212", 10, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
            ("sent_028497", 6, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
            ("sent_029050", 21, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
            ("sent_029050", 34, "черемухово", "RL", None, "RL", "Çeryomuxovo"),
        ),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} contextual reviews.")

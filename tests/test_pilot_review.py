import unittest

from inference.pilot_review import decisions, project
from inference.word_evidence import WORD


def sample(text, uid="short_000001"):
    return dict(
        id=uid,
        source=text,
        words=[
            dict(index=i, start=m.start(), end=m.end(), surface=m[0])
            for i, m in enumerate(WORD.finditer(text))
        ],
    )


class PilotTests(unittest.TestCase):
    def test_explicit_decisions_are_occurrence_specific(self):
        judgments = decisions("readings.psv", ("id", "surface"))
        self.assertEqual(judgments["44", "акты"]["suggestion"], "aqtı")
        self.assertNotIn(("4660", "акты"), judgments)
        self.assertEqual(judgments["458", "диванга"]["suggestion"], "divanğa")
        self.assertEqual(judgments["4778", "Айдаровка"]["suggestion"], "Aydarovqa")
        self.assertEqual(judgments["4778", "повестка"]["suggestion"], "povestka")
        self.assertEqual(judgments["115", "наган"]["suggestion"], "nagan")
        notes = decisions("notes.psv", ("id",))
        self.assertEqual(notes["2679",]["action"], "hold")

    def test_layout(self):
        s = "— «Юк»тан  2\u00a0сүз!"
        self.assertEqual(
            project(sample(s), ["Yuq", "tan", "süz"]), (s, "— «Yuq»tan  2\u00a0süz!")
        )
        self.assertEqual(
            project(sample("калдыр-мыйча"), ["qaldır-mıyça"])[1], "qaldır-mıyça"
        )

    def test_invalid_span_and_output(self):
        for bad in [[], ["aqtı", "aqtı"], ["акты"], ["aqtı!"], ["aq-tı"]]:
            with self.assertRaises(ValueError):
                project(sample("акты"), bad)
        r = sample("акты")
        r["words"][0]["start"] = 1
        with self.assertRaises(ValueError):
            project(r, ["aqtı"])

    def test_repair_is_local_and_nonmutating(self):
        s = "ХҮ гасырдан башлап"
        targets = ["XV", "ğasırdan", "başlap"]
        with self.assertRaises(ValueError):
            project(sample(s), targets, True)
        row = sample(s, "short_007938")
        self.assertEqual(
            project(row, targets, True), ("XV гасырдан башлап", "XV ğasırdan başlap")
        )
        self.assertEqual(row["source"], s)

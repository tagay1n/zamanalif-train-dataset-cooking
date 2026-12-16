from types import SimpleNamespace
import unittest

from inference.export_gates import check_duplicates, export, inspect


class ExportGateTests(unittest.TestCase):
    def setUp(self):
        self.resolver = SimpleNamespace(
            policy=export.parse_policy_overrides([])[0],
            context={},
            words={},
            resolutions={},
        )

    def issues(self, source="Мин", target="Min", **overrides):
        row = dict(
            sample_id="sent_030001",
            source=source,
            proposed_source=source,
            proposed_target=target,
            disposition="draft",
            words=[
                dict(
                    surface=source,
                    proposed=target,
                    start=0,
                    end=len(source),
                    index=0,
                    origin="U",
                    resolution=None,
                )
            ],
        )
        row.update(overrides)
        return inspect(row, self.resolver)[1]

    def test_exact_automatic_match(self):
        self.assertEqual(self.issues(), {})

    def test_model_cannot_supply_a_missing_review(self):
        issues = self.issues("Кала", "Qala")
        self.assertIn("unreviewed_word", issues)
        self.assertIn("not_ready", issues)

    def test_proposal_must_match_export_including_punctuation(self):
        self.assertIn("target_difference", self.issues(proposed_target="Min."))
        self.assertIn("word_difference", self.issues(target="Men"))
        self.assertIn("conversion", self.issues(target="Мин"))

    def test_holds_and_edits_do_not_pass(self):
        self.assertIn("pending_review", self.issues(disposition="hold"))
        self.assertIn("source_change", self.issues(proposed_source="Син"))

    def test_duplicate_and_conflict_block_both_rows(self):
        rows = [
            dict(id=str(n), source="Мин", target=t, issues={})
            for n, t in enumerate(("Min", "Men"))
        ]
        check_duplicates(rows, [dict(id="prior", cyrillic="Мин", zamanalif="Min")])
        self.assertEqual(rows[0]["issues"]["duplicate"], ["prior"])
        self.assertEqual(rows[0]["issues"]["conflicting_duplicate"], ["1"])
        self.assertEqual(rows[1]["issues"]["conflicting_duplicate"], ["prior", "0"])

    def test_near_matches_across_and_within_batches(self):
        from inference.near_matches import matches

        release = [
            dict(id="old", cyrillic="Я, шуннан нәрсә?", zamanalif="Ya, şunnan närsä?")
        ]
        rows = [
            dict(id="a", source="Йә, шуннан нәрсә?", target="Ya, şunnan närsä?"),
            dict(id="b", source="Гади сөйләм сүзләре.", target="Gadi söyläm süzläre."),
            dict(id="c", source="Гади сөйләм сүзләр.", target="Gadi söyläm süzlär."),
        ]
        self.assertEqual(
            list(matches(release, rows)), [("old", "a", "target"), ("b", "c", "near")]
        )

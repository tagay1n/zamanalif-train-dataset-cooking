import unittest
from collections import Counter
from types import SimpleNamespace
from unittest.mock import patch
from inference.inference import inspect_prediction
from inference.word_evidence import expected, historical
from inference.word_verify import align, assess, batch_ids
from zamanalif_selector.short_text import WORD
from tatar_preannotator.training_export import TokenConversion, parse_policy_overrides


class WordVerificationTests(unittest.TestCase):
    def align(self, s, raw, eos=True):
        tokens = [dict(start=m.start(), end=m.end()) for m in WORD.finditer(s)]
        return align(s, tokens, inspect_prediction({"cyrillic": s}, raw, eos))

    def test_alignment(self):
        spans = self.align("— Мин, мин 2 тапкыр!", "— Min, min 2 tapqır!")
        self.assertEqual([m[0] for m in spans], ["Min", "min", "tapqır"])
        self.assertEqual([m.start() for m in spans], [2, 7, 13])
        self.assertEqual(self.align("Әти-әни.", "Äti-äni.")[0][0], "Äti-äni")
        self.assertEqual(self.align("Мәгънә", "Mäğʼnä")[0][0], "Mäğʼnä")
        self.assertEqual(self.align("Мин", "Min\nMin")[0][0], "Min")

    def test_no_guessing_shifted_predictions(self):
        for pred in [
            "Min",
            "Min kötäм",
            "Min kötäм\nMin",
            "Min  kötäm",
            "Min kötäm.",
            "Min bik kötäm",
        ]:
            self.assertIsNone(self.align("Мин көтәм", pred))
        self.assertIsNone(self.align("Мин", "Min", False))
        self.assertIsNone(self.align("Мин 2", "Min 3"))

    def test_unresolved_even_when_model_matches_branch(self):
        policy, _ = parse_policy_overrides([])
        resolver = SimpleNamespace(
            policy=policy,
            words={},
            resolutions={},
            ordinary=lambda *args: TokenConversion(
                "такси", None, "U", "unreviewed_word"
            ),
        )
        t = expected(resolver, "Такси", "Такси")
        t["quote_boundary"] = False
        self.assertIsNone(t["expected"])
        self.assertIn("needs_dictionary", assess(t, t["branches"]["RL"], {}))

    def test_context_and_exceptions(self):
        t = dict(
            expected="İl",
            resolution=None,
            basis="dictionary",
            reviewed_origin="N",
            branches={"N": "Il", "RL": "İl"},
            quote_boundary=False,
        )
        self.assertEqual(assess(t, "İl", {"il": 1}), ["dictionary_exception"])
        t["branches"]["N"] = "İl"
        self.assertEqual(assess(t, "İl", {"il": 1}), [])
        self.assertEqual(assess(t, "il", {"il": 1}), ["case_mismatch"])
        self.assertIn("context", assess(t, "İl", {"il": 1, "ıl": 2}))
        self.assertIn("evidence_conflict", assess(t, "İl", {"ıl": 1}))
        self.assertIn("spelling_mismatch", assess(t, "Il", {"il": 1}))

    def test_historical_readings_are_clean_and_count_distinct_sentences(self):
        records = [
            ("old", "1һәм һәм һәм", '[{"text":"1һәм"},{"text":"һәм"},{"text":"һәм"}]')
        ]
        resolved = [
            (start, end, TokenConversion("һәм", latin, "N", "automatic"))
            for start, end, latin in [(0, 4, "1häm"), (5, 8, "häm"), (9, 12, "häm")]
        ]
        with patch("inference.word_evidence.records", return_value=records):
            data, counts = historical(
                None, SimpleNamespace(sentence=lambda *args: resolved), {"һәм"}
            )
        self.assertEqual(counts["ignored"], 1)
        self.assertEqual(list(data["һәм"]), ["häm"])
        self.assertEqual(data["һәм"]["häm"]["sentences"], 1)
        self.assertEqual(data["һәм"]["häm"]["occurrences"], 2)

    def test_balanced_pilot(self):
        rows = []
        for bucket, n in zip(
            ("1-3", "4-6", "7-10", "11-15", "16-20"), (2000, 2500, 2500, 2000, 1000)
        ):
            for i in range(n):
                rows.append(
                    dict(
                        id=str(len(rows)),
                        bucket=bucket,
                        category="everyday" if i < n * 3 // 10 else "difficult",
                    )
                )
        batches = batch_ids(rows)
        self.assertEqual(batches, batch_ids(reversed(rows)))
        self.assertEqual(Counter(batches.values()), {i: 100 for i in range(1, 101)})
        self.assertEqual(
            Counter(r["category"] for r in rows if batches[r["id"]] <= 5),
            {"everyday": 150, "difficult": 350},
        )

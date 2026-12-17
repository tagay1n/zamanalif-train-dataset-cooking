import unittest
from types import SimpleNamespace
from unittest.mock import patch
from inference.adjudicate import (
    REASONS,
    EXCLUDE,
    FIXED,
    CHOICES,
    paired,
    retokenize,
    approvals,
    review,
)
from inference.short_release import partition
from tatar_preannotator.spelling_validation import is_approved_spelling
from tatar_preannotator.short_reviewed_spellings import SHORT_SPELLINGS


class ShortReleaseTests(unittest.TestCase):
    def test_repairs_rebuild_offsets(self):
        source, target = paired(
            7982, "Истихфаф голәма кый ласың.", "İstixfaf ğoläma qıy lasıñ."
        )
        tokens = retokenize(source, target)
        self.assertEqual(len(tokens), 3)
        word = tokens[-1]
        self.assertEqual(source[word["start"] : word["end"]], "кыйласың")
        self.assertEqual(word["proposed"], "qıylasıñ")
        with self.assertRaises(ValueError):
            retokenize(source, target + "!")
        with self.assertRaises(ValueError):
            paired(7982, source, target)

    def test_paired_reconstruction_preserves_surrounding_text(self):
        source, target = paired(
            2208,
            "Сугыш уты кабызучыларның меню тынычлык лагереның уңышлары уңаю белән",
            "Suğış utı qabızuçılarnıñ menyu tınıçlıq lagerenıñ uñışları uñayu belän",
        )
        self.assertEqual(source, "Сугыш уты кабызучылар нәкъ менә тынычлык лагереның уңышлары уңае белән")
        self.assertEqual(target, "Suğış utı qabızuçılar näq menä tınıçlıq lagerenıñ uñışları uñayı belän")
        tokens = retokenize(source, target)
        self.assertEqual(len(tokens), 10)
        self.assertEqual(tokens[8]["proposed"], "uñayı")
        self.assertEqual(source[tokens[8]["start"]:tokens[8]["end"]], "уңае")

    def test_swap_coverage(self):
        self.assertEqual(sum(map(len, EXCLUDE.values())), len(REASONS))
        self.assertTrue(FIXED.keys() <= REASONS.keys())
        self.assertEqual(len(set(FIXED.values()) | set(CHOICES)), len(REASONS))

    def test_approval_scope(self):
        self.assertEqual(len(approvals()), 2359)
        for (sid, index, word), spellings in SHORT_SPELLINGS.items():
            self.assertTrue("sent_030001" <= sid <= "sent_040000")
            for t in spellings:
                self.assertTrue(is_approved_spelling(sid, index, word, t))
        self.assertFalse(is_approved_spelling("other", 2, "кубравия", "kubrawiä"))

    def test_unlisted_predictions_cannot_create_reviews(self):
        resolver = SimpleNamespace(context={})
        row = dict(sample_id="other", words=[dict(surface="Кала", proposed="Qala")])
        with patch(
            "inference.adjudicate.inspect",
            return_value=([], {"not_ready": ["unreviewed_word"]}),
        ):
            _, decisions, issues = review(row, resolver, {})
        self.assertEqual(decisions, [])
        self.assertIn("not_ready", issues)
        self.assertFalse(resolver.context)

    def test_holdout_groups_whole_documents(self):
        rows = [
            dict(id=str(i), bucket="1-3", category="everyday", source_id=doc)
            for i, doc in enumerate(["new", "new"] + ["old"] * 8)
        ]
        partition(rows, {"old"})
        self.assertEqual([r["split"] for r in rows], ["evaluation"] * 2 + ["train"] * 8)
        with self.assertRaises(ValueError):
            partition(rows, {"old", "new"})

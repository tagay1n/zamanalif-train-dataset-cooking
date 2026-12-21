import unittest
from inference.complement_release import finalize, replace_once
from inference.complement_audit import similar_sources
from tatar_preannotator.spelling_validation import is_approved_spelling


class ComplementReleaseTests(unittest.TestCase):
    def test_isolated_letter_approval_has_exact_scope(self):
        self.assertTrue(is_approved_spelling("sent_043228", 3, "я", "ya"))
        self.assertFalse(is_approved_spelling("sent_043228", 2, "я", "ya"))
        self.assertFalse(is_approved_spelling("sent_043228", 3, "я", "yä"))

    def test_no_silent_retargeting(self):
        for text in ("unrelated", "name name"):
            with self.assertRaises(ValueError):
                replace_once(text, "name", "replacement")

    def test_reserve_keeps_document_and_bucket(self):
        meta = dict(bucket="16-20", category="difficult")
        reserve = [None] * 50 + [dict(meta, source_id="second", sentence="Син сәхнәдә")]
        pair = dict(cyrillic="Үрнәк", zamanalif="Ürnäk")
        old = dict(source_id="first")
        source, _, doc = finalize(118, pair, meta, old, reserve)
        self.assertEqual((source, doc), ("Син сәхнәдә", "second"))
        for bad in (dict(meta, bucket="1-3"), dict(meta, category="everyday")):
            with self.assertRaises(ValueError):
                finalize(118, pair, bad, old, reserve)

    def test_similar_passages_include_variants_in_both_orders(self):
        source = "бер ике өч дүрт биш алты җиде сигез тугыз ун"
        rows = [
            dict(id=str(i), cyrillic=text)
            for i, text in enumerate(
                [source, source + " бер", source + " ике өч дүрт", "бер ике өч"]
            )
        ]
        self.assertEqual(list(similar_sources(rows)), [("0", "1")])
        self.assertEqual(list(similar_sources(rows[::-1])), [("1", "0")])

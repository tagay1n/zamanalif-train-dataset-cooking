import unittest
from inference.full_review import assignments, decide, assemble
from inference.latest_evidence import aligned_words
from inference.review_reports import categorise


class ReviewTests(unittest.TestCase):
    def test_mask_foreign_text_and_reject_shift(self):
        self.assertEqual(
            list(aligned_words("Ул NASA белән.", "Ul NASA belän.")),
            [(0, "Ул", "Ul"), (8, "белән", "belän")],
        )
        self.assertEqual(list(aligned_words("Ул кайтты", "Qayttı")), [])
        self.assertEqual(
            list(aligned_words("«Юк»тан", "«Yuq»tan")),
            [(1, "Юк", "Yuq"), (4, "тан", "tan")],
        )
        self.assertEqual(
            list(aligned_words("ь ъ", "ь ъ")), [(0, "ь", "ь"), (2, "ъ", "ъ")]
        )

    def test_new_release_replaces_stale_evidence(self):
        w = dict(
            word="тәүфыйк",
            surface="Тәүфыйк",
            expected="Täüfıyq",
            model="Täüfıyq",
            phase4_history={"täüfıyq": 1},
            history={"täwfıyq": 2},
        )
        self.assertEqual(decide(w, None)[0], "Täwfıyq")

    def test_no_blind_transfer(self):
        decisions, _ = assignments()

        def proposal(n, word, h):
            w = dict(word=word, surface=word, expected=None, model="wrong", history=h)
            return decide(w, decisions[f"short_{n:06}", word])[0]

        self.assertEqual(proposal(3539, "авар", {"avar": 8}), "awar")
        self.assertEqual(proposal(6119, "наган", {"nağan": 1}), "nagan")
        self.assertEqual(proposal(3710, "сок", {"sok": 3}), "Soq")
        self.assertEqual(proposal(75, "ав", {"aw": 5}), "AB")

    def test_repair_has_matching_source(self):
        row = dict(
            id="test",
            source="иц!",
            words=[
                dict(index=0, start=0, end=2, surface="иц", repair="иң", proposed="iñ")
            ],
        )
        self.assertEqual(assemble(row), ("иң!", "iñ!"))
        self.assertEqual(row["source"], "иц!")
        row["words"][0]["proposed"] = "иң"
        with self.assertRaises(ValueError):
            assemble(row)

    def test_group_priority(self):
        self.assertEqual(
            categorise(dict(disposition="repair", review_notes=[("names", "")]), {}),
            "01-source",
        )
        self.assertEqual(
            categorise(
                dict(disposition="hold", batch=8, review_notes=[("export", "")]), {}
            ),
            "07-export",
        )

    def test_approved_source_edits_are_occurrence_specific(self):
        from inference.full_review import apply_corrections

        row = dict(
            id="short_006663",
            batch=66,
            source="Соцгы потиҗәләр партиянец.",
            proposed_target="Soñğı poticälär partiäneñ.",
            review_notes=[("source", "Pending correction")],
            words=[
                dict(index=0, start=0, end=5, surface="Соцгы", proposed="Soñğı"),
                dict(
                    index=1, start=6, end=15, surface="потиҗәләр", proposed="poticälär"
                ),
                dict(
                    index=2, start=16, end=25, surface="партиянец", proposed="partiäneñ"
                ),
            ],
        )
        with self.assertRaises(ValueError):
            apply_corrections(dict(row, proposed_target="changed"), {})
        apply_corrections(row, {})
        self.assertEqual(row["source"], "Соңгы потиҗәләр партиянең.")
        self.assertEqual(row["original_source"], "Соцгы потиҗәләр партиянец.")
        self.assertEqual(row["disposition"], "hold")
        self.assertEqual(row["words"][2]["word"], "партиянең")
        self.assertEqual(assemble(row), (row["source"], row["proposed_target"]))

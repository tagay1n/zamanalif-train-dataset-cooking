import unittest
from inference.inference import inspect_prediction


class InferenceTests(unittest.TestCase):
    def test_exact_repeat_preserves_raw(self):
        raw = "Min taksi kötäm\n" * 7
        out = inspect_prediction({"cyrillic": "Мин такси көтәм"}, raw, True)
        self.assertEqual(out["raw_prediction"], raw)
        self.assertEqual(out["prediction"], "Min taksi kötäm")
        self.assertEqual(out["flags"], ["repeated_lines"])

    def test_differing_lines_are_never_collapsed(self):
        raw = "Salam!\nSälam!"
        out = inspect_prediction({"cyrillic": "Сәлам!"}, raw, False)
        self.assertEqual(out["prediction"], raw)
        self.assertTrue(
            {"multiline", "format", "missing_eos", "word_count"} <= set(out["flags"])
        )

    def test_malformed(self):
        for raw, flag in [
            ("", "empty"),
            ("yäь", "invalid_output"),
            ("Yä!", "format"),
            ("yä", "case_count"),
            ("�", "invalid_output"),
        ]:
            self.assertIn(
                flag, inspect_prediction({"cyrillic": "Я"}, raw, True)["flags"]
            )

    def test_punctuation_and_apostrophe(self):
        self.assertEqual(
            inspect_prediction({"cyrillic": "Мәгънә."}, "Mäğʼnä.", True)["flags"], []
        )


class ResumeTests(unittest.TestCase):
    def test_completed_parts_reused_and_mismatches_rejected(self):
        from pathlib import Path
        import tempfile
        from unittest.mock import patch, Mock
        from inference import inference as job

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "parts").mkdir()
            (root / "model").mkdir()
            (root / "model" / "transliteration_settings.json").write_text(
                '{"max_source_tokens":1024}'
            )
            rows = [dict(id=f"short_{i:06}", cyrillic="Мин") for i in range(1, 12001)]
            (root / "input.jsonl").write_text("".join(map(job.encode, rows)))
            for start in (0, 6000):
                (root / "parts" / f"{start:06}.jsonl").write_text(
                    "".join(
                        job.encode(job.inspect_prediction(r, "Min", True))
                        for r in rows[start : start + 6000]
                    )
                )
            torch = Mock()
            torch.__version__ = "test"
            torch.cuda.get_device_name.return_value = "test"
            transformers = Mock()
            transformers.__version__ = "test"
            with (
                patch.object(job, "ROOT", root),
                patch.object(job, "MODEL", root / "model"),
                patch.dict("sys.modules", torch=torch, transformers=transformers),
                patch("builtins.print"),
            ):
                job.run(6000, False)
                transformers.AutoModelForSeq2SeqLM.from_pretrained.assert_not_called()
                self.assertEqual(len(job.read(root / "predictions.jsonl")), 12000)
                self.assertTrue(job.read(root / "progress.json")[0]["finished"])
                with self.assertRaisesRegex(ValueError, "settings changed"):
                    job.run(3000, False)

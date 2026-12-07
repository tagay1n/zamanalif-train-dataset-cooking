from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tatar_preannotator.training_export import export_training_dataset
from tools.verify_training_export import _row_difference, main
from test_training_export import _write_db


class VerifyTrainingExportTests(unittest.TestCase):
    def test_offsets_count_decoded_characters_and_handle_prefixes(self):
        baseline = {"id": "sample", "cyrillic": "Әни", "zamanalif": "Äni"}
        expected = json.dumps(baseline).encode()
        for field, value, offset in (("cyrillic", "Әнә", 2), ("zamanalif", "Än", 2), ("zamanalif", "Änil", 3)):
            with self.subTest(value=value):
                actual = json.dumps({**baseline, field: value}, ensure_ascii=False).encode()
                message = _row_difference(expected, actual)
                self.assertIn(f"sample 'sample', field {field!r}, zero-based character offset {offset}", message)

    def test_exact_match_and_first_difference(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            rows = [{"id": "sample", "text": "OK", "tokens": []}]
            source = _write_db(root / "source.sqlite", rows)
            original = source.read_bytes()
            reference = _write_db(root / "reference.sqlite", rows)
            baseline = root / "expected.jsonl"
            args = ["--db", str(source), "--baseline", str(baseline), "--choice", "E_GLIDE=plain"]
            summary = export_training_dataset(reference, baseline, choice_overrides=["E_GLIDE=plain"])
            stdout = StringIO()
            with redirect_stdout(stdout):
                self.assertEqual(main(args), 0)
            self.assertIn("Verified 1 row.", stdout.getvalue())

            expected = baseline.read_bytes()
            for content, message in (
                (expected.replace(b"OK", b"no"), "sample 'sample', field 'cyrillic', zero-based character offset 0"),
                (json.dumps(json.loads(expected)).encode(), "sample 'sample', serialization differs"),
                (expected.replace(b'"sample"', b'"other"'), "baseline 'other', export 'sample'"),
                (b"", "baseline end of file, export 'sample'"),
                (expected + expected, "baseline 'sample', export end of file"),
            ):
                with self.subTest(message=message):
                    baseline.write_bytes(content)
                    stderr = StringIO()
                    with redirect_stderr(stderr):
                        self.assertEqual(main(args), 1)
                    self.assertIn(message, stderr.getvalue())
                    self.assertEqual(baseline.read_bytes(), content)
            baseline.write_bytes(expected)
            data = json.loads(summary.manifest_path.read_bytes())
            for changed, message in (
                (data, "manifest serialization differs"),
                ({**data, "counts": {**data["counts"], "duplicate_pairs": 99}}, "manifest.counts.duplicate_pairs"),
            ):
                summary.manifest_path.write_text(json.dumps(changed), encoding="utf-8")
                stderr = StringIO()
                with redirect_stderr(stderr):
                    self.assertEqual(main(args), 1)
                self.assertIn(message, stderr.getvalue())
            self.assertEqual(source.read_bytes(), original)

# Working on the Zamanalif dataset

The pipeline selects Tatar sentences, stores annotations and reviews in SQLite, and exports Cyrillic/Zamanalif training pairs. The two command entry points are `zamanalif-select` and `python -m tatar_preannotator`. The [README](README.md) has invocation examples for each stage.

| Task | Start here | Focused tests in `tests/` |
| --- | --- | --- |
| Candidate selection and scoring | `src/zamanalif_selector/selector.py`, `features.py` | `test_cli.py`, `test_selector_report.py`, `test_features.py` |
| Pre-annotation and response validation | `src/tatar_preannotator/annotate.py`, `validate.py` | `test_preannotator_annotate.py`, `test_preannotator_validation.py` |
| Transliteration and DSL alternatives | `word_export.py` computes spellings. `conversion.py` defines and resolves DSL choices. See the [conversion rules](docs/zamanalif_conversion_rules.md). | `test_zamanalif_pdf_reference.py`, `test_antat_gold_reference.py`, `test_conversion_dsl.py` |
| Label Studio review | `word_export.py`, `contextual_review.py`, `labelstudio_import.py`. Word-family spelling transfers live in `family_spellings.py` and policy variants in `review_variants.py`. See the [annotation scope](docs/annotation_scope.md). | `test_preannotator_word_export.py`, `test_contextual_review.py`, `test_labelstudio_import.py` |
| Training export and spelling validation | `training_export.py`, `spelling_validation.py`. Word-wide and occurrence-specific approvals live in `reviewed_spellings.py`. | `test_training_export.py` |
| Corpus search and corrections | `corpus_index.py`, `corpus_corrections.py` | `test_corpus_audit.py` |

When changing how selection replaces sample tables, run both `test_cli.py` and `test_corpus_audit.py` to cover annotation state and search index invalidation.

Use the project virtual environment from the repository root. Run one test file by name or omit the pattern for the full suite.

```sh
.venv/bin/python -m unittest discover -s tests -p 'test_training_export.py'
.venv/bin/python -m unittest discover -s tests
```

For changes that should preserve training output, run `.venv/bin/python tools/verify_training_export.py`. It exports a temporary copy of `data/zamanalif.sqlite` and compares both files against `data/training.jsonl` and its manifest. For another corpus or policy, pass `--db`, `--baseline`, and the same `--choice RULE=OPTION` arguments used for its export.

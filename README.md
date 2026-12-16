# Tatar Cyrillic to Zamanalif

The local training export contains 28,841 parallel sentence pairs. Each JSONL record has an `id`, a Cyrillic source and its reviewed Zamanalif spelling. The dataset card explains the conversion policy, deliberate departures from the reference, and decisions the reference leaves open. [Hugging Face release](https://huggingface.co/datasets/yasalma/tt-cyrillic-to-latin-zamanalif) · [Dataset card](DATASET_CARD.md)

## Reproduce the release

The local `data/zamanalif.sqlite` holds the source sentences and spelling decisions. The corresponding release files are `data/training.jsonl` and `data/training.jsonl.manifest.json`. The database is required to reproduce the export and is stored outside Git.

The [verified release](audit/occurrence_review/review-26-30/C01-J08-release.json) covers all 30 review batches. It includes the [reviewed duplicate selections](audit/occurrence_review/near-duplicates-after-J08/auto-review.md). The [omission ledger](audit/occurrence_review/review-26-30/C01-J08-omissions.tsv) maps excluded IDs from the preceding release to their retained examples.

From the repository root, install the project once and verify the release. Verification exports a temporary copy of SQLite and compares both output files byte for byte.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -e .
.venv/bin/python tools/verify_training_export.py
```

After an approved correction, regenerate the release from SQLite.

```sh
.venv/bin/python -m tatar_preannotator training-export \
  --db data/zamanalif.sqlite --output data/training.jsonl
```

The manifest records the spelling policy, exported count, duplicates and skipped sentences. To compare an alternative policy, export to a separate path and pass the same `--choice RULE=OPTION` to the exporter and verifier, and point the verifier’s `--baseline` at that export.

## Inspect a spelling

The word-by-word review covers [batches 1–5](audit/occurrence_review/batches-1-5.md), [6–10](audit/occurrence_review/batches-6-10.md), [11–15](audit/occurrence_review/batches-11-15.md), [16–20](audit/occurrence_review/repeat-16-20/README.md), [21–25](audit/occurrence_review/review-21-25/README.md) and [26–30](audit/occurrence_review/review-26-30/README.md). The [checkpoint](audit/occurrence_review/checkpoint.json) records the current release. Audit row numbers refer to the export used for each review. Use stable IDs to locate sentences after deduplication. [Full audit index](audit/full_scan/README.md) · [Hyphen findings](audit/hyphen_components/README.md)

To locate a form in the live database, build the search index and query either `cyrillic` or `zamanalif`. Rebuild the index after external database edits or a change of export policy.

```sh
.venv/bin/python -m tatar_preannotator corpus-audit reindex --db data/zamanalif.sqlite
.venv/bin/python -m tatar_preannotator corpus-audit search --query Сылва --mode exact
```

Apply approved corrections to SQLite before exporting. A dictionary correction sets the reading for a word form. A contextual correction targets one token in one sentence. The input is a JSON array. A dictionary edit supplies `kind: "dictionary"`, the normalized `word` and the approved `value`. A contextual edit supplies `kind: "contextual"`, the `sample_id`, zero-based `token_index` and `value`. The CLI previews the affected occurrences and creates a database backup on apply.

```sh
.venv/bin/python -m tatar_preannotator corpus-audit preview --input corrections.json > preview.json
.venv/bin/python -m tatar_preannotator corpus-audit apply --input preview.json
```

For the optional browser interface, install `.[audit]` and run `.venv/bin/python -m tatar_preannotator corpus-audit serve`. The [maintenance guide](AGENTS.md) lists code entry points and tests.

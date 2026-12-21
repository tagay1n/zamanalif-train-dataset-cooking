# Tatar Cyrillic to Zamanalif

The local release pairs 45,000 Cyrillic Tatar texts with their Zamanalif spellings in one training split. The [Hugging Face dataset](https://huggingface.co/datasets/yasalma/tt-cyrillic-to-latin-zamanalif) is published separately. You can use the JSONL file without the local database or annotation tools.

- [Dataset card](DATASET_CARD.md) — load the data, inspect a pair and plan an evaluation split.
- [Spelling guide](DATASET_CARD.md#spelling-guide) — check conversion rules, exceptions and examples in context.
- [Abbreviation index](DATASET_CARD.md#abbreviation-index) — look up a spelling by its Cyrillic base.

## Selection for the 45,000-pair release

The original run used the 38,841-pair baseline. The [release audit](audit/45k/README.md) records the final changes and overlap checks. To run selection again, use a separate output directory and the intended baseline.

From the repository root, use a Hugging Face account with access to
`yasalma/tt-structured-content` or append `--parquet-dir PATH` for local
`tatar_structured_content_*.parquet` shards.

```sh
.venv/bin/zamanalif-select short \
  --config configs/complement-45k.yaml \
  --output-dir data/complement-rerun
```

The [configuration](configs/complement-45k.yaml) requests 6,159 new sources
and 1,232 reserves. The selector counts Cyrillic words including hyphenated
compounds as single words. Length and targeted/everyday quotas are fixed.
The six topic goals guide ranking. Signals use reviewed readings, context
cues, error-derived stems and surface patterns. A topic match or estimated
spelling reuse still needs verification during annotation.

Follow timestamped milestones and live progress bars on stderr. Redirected
runs print periodic counts. Add `--quiet` to suppress progress. Rerun the same
command after interruption to recover the active checkpoint. Append
`--resume` to reuse completed results. Use a fresh output directory for
changed inputs or configuration.

Open `report.md` for quota coverage, review estimates and shortages. Exit
code 2 indicates unfilled slots. Inspect `report.json`, `coverage.csv` and
`manifest.json` for details. Keep `selected.jsonl`, `reserve.jsonl` and
`review.jsonl` together for later model-assisted conversion and review.
Selection reads the current release and writes only to the selection directory.

## Reproduce the release

The local `data/zamanalif.sqlite` holds the source sentences and spelling decisions. The corresponding release files are `data/training.jsonl` and `data/training.jsonl.manifest.json`. The database is required to reproduce the export and is stored outside Git.

The [release record](audit/45k/release.json) contains file hashes and verification results. The [audit notes](audit/README.md) track review decisions and changes between releases.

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

Review row numbers refer to the version used for that audit. Use the stable sentence ID to find an example in the latest release. [Audit tools and earlier reviews](audit/README.md)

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

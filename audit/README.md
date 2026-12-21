# Zamanalif audit

The [45,000-pair audit](45k/README.md) covers the current local release, the final review and related examples to keep together during evaluation.

The [earlier release record](short-v1/release.json) identifies the combined 38,841-pair baseline. [Decisions](short-v1/decisions.md) record the short review. The [ledger](short-v1/release-edits.tsv) uses one-based combined rows and zero-based Unicode character offsets in the original fields. Apply edits from right to left within each field. The six paired repairs include two changes within each script for `sent_032208`.

## Review workflow

1. Run `.venv/bin/python tools/verify_training_export.py`. Record hashes of the release, SQLite, [card](../DATASET_CARD.md) and reference PDF before review. Identify changed inputs and use stable IDs to track earlier examples.
2. Keep the model’s actual errors separate from annotation disagreements. Look for comparable contexts in the existing release. The current release ends at row 45,000 with ID `sent_046159`.
3. Review both complete sentences in order, including ordinary words, hyphen components and word boundaries. Record occurrence counts, unresolved questions and the next unfinished row in each batch. Only repair source noise when leaving it would teach a misleading conversion.
4. After adjudication, check new pairs against each other and the existing release for [near duplicates](../inference/near_matches.py). Verify approved changes by exact field and offset before replacing the baseline.

The reusable scripts in `full_scan/` compare readings, references and inflections. Run `index.py` against the local release before `rules.py`. The latter produces the PDF example table used by `hyphen_components/scan.py`. These scripts write local working files. The index checks its input hashes before resuming.

## Earlier reviews

The original 30 batches, full scan and hyphen review are preserved in Git at `62339dbbb03908eee4e32a49a1daf58f064a2b17`. For example, run `git show 62339db:audit/occurrence_review/checkpoint.json` for the previous release checkpoint. The [archived audit](https://github.com/tagay1n/zamanalif-train-dataset-cooking/tree/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit) includes the old proposal tables and duplicate decisions. Earlier readings may have been superseded.

# Review of the 45,000-pair local release

The combined export retains the IDs and order of all 38,841 earlier rows. The 6,159 new rows use IDs `sent_040001` through `sent_046159`. IDs identify samples and have gaps among earlier records. The [release record](release.json) includes file hashes, counts and checks.

## Verified rescan

After reviewing the added pairs in context, we applied 191 Latin and nine Cyrillic replacements across 180 rows. The ledger in `rescan/release-edits.tsv` covers 22 earlier rows and 158 added rows. The report in `rescan/export-verification.json` records the original and updated hashes and the exact comparison. The 6,159 added rows now have 985 contextual readings. The overlap table is unchanged.

## Original integration review

Every added pair passed token alignment, source/target reconstruction and production conversion checks. Contextual review focused on disagreements, uncertain readings, repetition and source quality. At integration, the 88,623 word positions included 882 occurrence-specific readings stored in SQLite. Of those, 175 resolved contextual homonyms and 129 supplied readings for previously unreviewed words. The remaining 578 differed from automatic or dictionary defaults. Origin labels serve the conversion workflow and are not independently validated etymologies.

The [change ledger](final-review.tsv) compares the reviewed drafts with the integrated pairs. It records 11 reserve substitutions, 16 source repairs and 22 further target-only edits. One substitution removes a Ж/Җ variant of an existing sentence. Ten replace damaged passages, including a repeated budget clause and four consecutive copies of a noun. The replacements keep the same length and difficulty categories. Ordinary repetitions in dialogue and prose remain. The ledger contains identifiers and reasons only. Source material from before privacy review stays local.

The [scoped spelling approvals](../../src/tatar_preannotator/complement_spellings.py) identify reviewed spellings by sentence, token index and Cyrillic form. These cover decisions such as omitted ё, Arabic hamza, stem-final ц, loanword suffixes, geometry labels and isolated letters. They do not change the default reading of a word in other sentences. The earlier G19P decision uses an editorial ё reading for all ten flagged occurrences.

## Duplicate and split checks

There are 45,000 distinct IDs, 45,000 distinct Cyrillic strings and 45,000 distinct Latin strings. SQLite contains historical annotations excluded during export. The manifest's 40 duplicate pairs, 672 previously reviewed exclusions and four layout exclusions are counts of omitted records.

The [overlap table](overlap.tsv) contains 618 distinct candidate pairs involving 998 records, all in the earlier release. A pair may pass several checks.

- One Cyrillic pair and two Latin pairs share a case-folded alphanumeric form. In `sent_013389` and `sent_016373`, removing punctuation merges article numbers 3.1 and 31. In `sent_032692` and `sent_039220`, Йә and Я yield the same Latin spelling with different punctuation.
- The [character screen](../../inference/near_matches.py) flagged 394 pairs. It uses nine-character anchors and a length-dependent edit limit of up to six edits. Short strings may escape the screen.
- For sources with at least seven Cyrillic words, 448 pairs share at least 85% of their combined set of three-word sequences. This check can group administrative templates that differ in names, numbers or dates.

Keep each [connected group](overlap-groups.tsv) in one split to reduce evaluation leakage. The group label is its lowest sample ID. The 461 groups are candidates for review, not a deletion list. These checks do not establish that unrelated IDs come from different documents or catch all paraphrases and embedded excerpts.

## Reproduction

Run `.venv/bin/python tools/verify_training_export.py` from the repository root to compare a fresh SQLite export with the JSONL and its manifest. Run `.venv/bin/python -m inference.complement_audit` to recreate the overlap report under `data/complement-45k/final/`. The original input snapshot and final pre-integration backup are local working files. The [reconciliation script](../../inference/complement_release.py) reads the archived baseline and writes local checks. It does not publish or install a release.

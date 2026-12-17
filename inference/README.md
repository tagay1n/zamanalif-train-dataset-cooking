# Short sentence inference

This is the historical short-v1 workflow. It produced proposals and an isolated
review database for 10,000 short texts. The staging files have been removed.
The selection IDs, hashes and experimental partitions in these scripts belong
to that run. Use the [main export instructions](../README.md#reproduce-the-release)
for the combined release and the [audit notes](../audit/README.md) for a new
extension. Keep inputs, outputs and model weights private.

## Freeze the inputs once

From the repository root, run `.venv/bin/python inference/prepare.py` on a fresh
selection. It refuses to overwrite `data/short-v1/inference/input.jsonl`.
The original selected rows receive IDs short_000001 through short_010000.
Reserve IDs continue through short_012000. Retain the original selector files
and this mapping together. For replacements, keep the reserve ID and record
the replaced ID in a separate review log. Do not rerun selection into the same
folder while working with these IDs.

## Run on Yasalma

The deployed directory is `/workspace/zamanalif-inference/`. For a new baseline,
use a new folder containing `input.jsonl`, `inference.py` and `inference.ipynb`.
Run from the researcher environment with the existing ByT5 checkpoint available
at the path specified by MODEL. The recorded environment uses Python 3.12,
PyTorch 2.8.0+cu128 and Transformers 4.57.6.

```bash
python -Bu inference.py --demo
python -Bu inference.py --batch-size 128
```

The notebook reads existing results by default. DEMO and RUN are opt-in.
The CLI and notebook use the same lock. To resume an interrupted batch run,
rerun the second command with unchanged script, inputs, checkpoint and runtime.
The manifest records checksums and generation settings. Part files contain
complete batches sorted by UTF-8 input length. Progress is written after each
batch. Only consume the final files when progress.json has finished set to true.

Greedy decoding uses the saved model, one beam, no sampling, a maximum length
of 1,025 and no source truncation. This run uses the saved model's float32
weights and 128 length-grouped inputs per batch. The original evaluation used
batches of four. Do not assume bitwise identical predictions.

## Verify the local copy

Copy manifest.json, predictions.jsonl, anomalies.jsonl and progress.json from
the completed run alongside the original input.jsonl. From the repository root
run `.venv/bin/python inference/verify.py`. This checks hashes, original text,
IDs, order, subsets, flags and counts, then writes summary.json by bucket.

Each prediction preserves raw_prediction after tokenizer decoding with special
tokens skipped. Only identical repeated lines are collapsed for prediction.
The anomaly file contains every flagged row. Flags can overlap. They cover
missing end tokens, repeated or differing lines, empty output, remaining Cyrillic
or replacement characters, word count changes, extreme length, formatting and
uppercase count changes. None of these checks establish spelling correctness.
The reference-free flag rate cannot be interpreted as CER or accuracy.

## Phase 3 source review

Use `data/short-v1/phase3/selected.jsonl` and the matching
`phase3/predictions.jsonl` for annotation. Join on `id`. A slot is the
one-based position in the frozen selection. A replacement keeps its own ID.
The prediction's subset records where it came from. Every row in this curated
pair is now selected, including replacements.

Run `.venv/bin/python inference/curate.py` from the repository root to verify
and rebuild the derived files from the original run, the priority list,
`phase3/replacements.jsonl` and the frozen `phase3/supplement/` run.
The replacement map contains source review judgments. Keep it with the original
source files and predictions. The supplemental script uses the same generation
settings with a different expected row count, ID range and demo indices.

The source review combined inspection of flagged examples, pattern screening
and Russian dictionary matches. A dictionary match alone cannot distinguish
Russian text from shared words or loans. Some complete formal sentences and
names in context were retained. No model prediction is an approved spelling.
The decisions file covers priority rows and additional exclusions. Unused
reserves have not all passed review. Screen them again before future use.

## Phase 4 — word-level verification

From the repository root, run these in order after Phase 3.

```sh
.venv/bin/python -m inference.word_evidence
.venv/bin/python -m inference.word_verify
```

The first command stages the 10,000 selected sources as pending in
`data/short-v1/phase4/working.sqlite`. It reuses that frozen copy on reruns
and checks its digest and the selection against `snapshot.json`. Keep the copy
unchanged. The release policy, prior annotations and spelling rules supply
the historical readings in `evidence.jsonl` and the independent token analysis
in `independent.jsonl`. Historical counts describe previous usage.

The second command checks draft spans and export rules, then compares the
model output. If the sequence of word boundaries and intervening text fails
to align, all model words in that sentence stay unassigned. Isolated token
export warnings need checking in context. Agreement measures consistency
with the independent conversion. Only reviewed references can establish CER.

Use the verification directory printed by the command. A changed rerun can
produce a directory with a digest suffix. Inside it, `report.json` summarizes
overlapping review reasons and `review.csv` lists flagged word occurrences.
Use `batches/001.jsonl` through `005.jsonl` for the first 500 sentences,
including unflagged controls and sentence-level warnings omitted from the CSV.
Each of the 100 batches preserves the length distribution and 70/30 mix.

In `verification.sqlite`, use `sentences.sample_id` to look up the working
copy. For example, inspect the first batch with its historical examples.

```sql
SELECT s.sample_id, s.source, w.idx, w.surface, w.model, w.expected,
       w.reasons, e.readings
FROM sentences s JOIN words w USING (id) JOIN evidence e USING (word)
WHERE s.batch = 1 AND w.status = 'review'
ORDER BY s.id, w.idx;
```

Drafts and predictions stay in the verification files. No command in this
phase approves annotations or updates the production database.

## Phase 5 — pilot review

The judgments in `pilot/readings.psv` and `pilot/notes.psv` apply only to
batches 001–005. A numeric key such as 44 means `short_000044`. Each reading
selects a specific surface in its sentence. An unlisted word retains its
independent Phase 4 spelling. All unresolved readings, disagreements,
unaligned words and export warnings require an explicit decision. Source
notes also record where printed noise was deliberately retained.

To reproduce the review in the original environment, from the project root run

```sh
.venv/bin/python -m inference.pilot_index
.venv/bin/python -m inference.pilot_review
```

The first command rebuilds the historical word index from the frozen working
copy. Skip it if the saved index is present. The second checks input hashes
and replays the recorded judgments. If a release or snapshot has changed,
compare its differences before carrying judgments forward. Never apply the
pilot readings as global dictionary edits.

In `data/short-v1/phase5/`, start with `decisions.md` for holds, the proposed
source repair and changed drafts. The 500-row `review.csv` includes the controls.
In `audit.jsonl`, word offsets refer to the unchanged source. The prediction
is the Phase 4 cleaned text. Original generations remain in Phase 3.
`parallels.jsonl` links decisions to earlier excerpts and other candidate IDs.
`history.jsonl` covers the broader word families. History counts distinct
sentences per reading. Release counts use occurrences in pairs whose entire
layouts align. The two sources overlap. Candidate predictions do not count as
historical evidence.

A draft is a proposed reading awaiting annotation. Held rows and the proposed
repair require separate decisions. None of these files are training inputs.

## Phase 6 — review and discussion

Run `.venv/bin/python -m inference.full_review` from the repository root.
It reads the frozen candidate batches and pilot judgments, then indexes the
current `data/training.jsonl` directly. The export manifest must agree with
the row count and the selected policy. Every run refreshes the evidence for
all 100 batches including the pilot, leaving the original pilot files intact.
Contextual judgments are tied to the checked input hashes. If the export
changes, check the new conflicts before adopting any drafts.

Open `data/short-v1/phase6/discussion.md` first. The eight groups contain
proposed edits, generation issues and holds, with one primary group per row.
The complete `review.csv` includes the controls. The 100 JSONL files under
`batches/` together reproduce `audit.jsonl`. Offsets refer to original text.
Only `proposed_source` contains suggested OCR repairs.

The evidence index in `latest-evidence.jsonl` counts whole words and records
sample excerpts. A different whitespace layout rejects the pair for word
alignment. A different punctuation layout within one token excludes that token.
The `history`, `previous_examples` and `release_occurrences` fields use this
export. `phase4_history` is retained for comparison. An empty history means
there is no safely aligned exact example. The report lists both occurrence
counts and distinct forms without such a precedent.

`review/decisions.psv` records occurrence overrides. `context.psv` covers the
remaining unresolved homonyms in these specific batches. `holds.psv` flags
uncertain contexts. A single observed spelling can supply a draft where the
rule and model disagree, subject to those overrides. A branch match without
prior evidence remains a proposal. Each spelling with multiple readings in
this set must appear in `variants.psv`. Do not use any of these tables as
global spelling replacements. No command here approves or exports training rows.

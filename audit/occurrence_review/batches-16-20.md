# Batches 16–20

**Final review.** The [second review](repeat-16-20/README.md) supersedes the provisional totals below. It covered the same 5,000 IDs and 201,764 source words. The [decisions](repeat-16-20/index.md) and [verified release](repeat-16-20/RC01-RX01-release.json) include comparisons outside those batches. The next unreviewed ID is `sent_020440` at row 19,994 of 29,515.

## First pass

[Review groups](review-16-20/README.md) · [All findings](review-16-20/queue.tsv) · [Checkpoint](checkpoint.json) · [Near-duplicate screen](near-duplicates-after-15/README.md)

**Provisional findings.** The [quality check](review-16-20/quality-check.md) identified missed cases after the first pass. All 5,000 pairs from `sent_015402` to `sent_020439` were reviewed in export order. The [input hashes](batch-16/inputs.json) match the release after batch 15. Three of the 30 pairs removed in that release had already been reviewed, so the first remaining ID moved to row 14,995. Each batch has its own input record. All 5,000 sources and targets matched the corresponding SQLite records under the manifest policy.

| Batch | Rows and findings | Pairs | Words per side | Internal hyphens | Clear | Judgment | Records |
|---|---|---:|---:|---:|---:|---:|---|
| [16](batch-16/summary.md) | [14,995–15,994](batch-16/findings.tsv) | 1,000 | 40,705 | 541 | 8 | 5 | [Coverage](batch-16/coverage.tsv) · [Checkpoint](batch-16/checkpoint.json) |
| [17](batch-17/summary.md) | [15,995–16,994](batch-17/findings.tsv) | 1,000 | 40,344 | 459 | 8 | 11 | [Coverage](batch-17/coverage.tsv) · [Checkpoint](batch-17/checkpoint.json) |
| [18](batch-18/summary.md) | [16,995–17,994](batch-18/findings.tsv) | 1,000 | 40,186 | 489 | 6 | 4 | [Coverage](batch-18/coverage.tsv) · [Checkpoint](batch-18/checkpoint.json) |
| [19](batch-19/summary.md) | [17,995–18,994](batch-19/findings.tsv) | 1,000 | 40,352 | 473 | 7 | 9 | [Coverage](batch-19/coverage.tsv) · [Checkpoint](batch-19/checkpoint.json) |
| [20](batch-20/summary.md) | [18,995–19,994](batch-20/findings.tsv) | 1,000 | 40,177 | 448 | 8 | 4 | [Coverage](batch-20/coverage.tsv) · [Checkpoint](batch-20/checkpoint.json) |
| **Total** | **14,995–19,994** | **5,000** | **201,764** | **2,410** | **37** | **33** | |

The 37 clear proposals affect 33 sentences. Of these proposals, 35 change the Latin reading and two restore source ҮК while keeping ÜK. The 33 judgment calls affect 30 sentences. Row 19,159 has both kinds, giving **62 distinct affected sentences**. No changes were applied.

## How to read the records

Each letter sequence counts once with its internal hyphenated components, apostrophes or discretionary breaks. Numerals and surrounding marks were checked separately from word counts. Word numbers start at one and offsets at zero. Each side has the same word count and separator sequence for every pair. No words were added, omitted, split or joined by conversion. Three discretionary breaks disappeared inside words at 15,962 and 16,960. The internal apostrophes in об’ектларын at 16,963 and Хәй’йә at 19,159 were handled inside the words. The spelling of the latter remains open. The existing join in номерлыРоссия at 19,980 is preserved.

Apply the [reference PDF](<../../docs/Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>) and [documented decisions](../../DATASET_CARD.md) first. Check comparable uses second. For example, at 16,163 the two film crew surnames have a dative after v. The subjects and three adjacent recipients support -qa. A settlement ending in -овка keeps -ka. In the two references to the eleventh day, 15,253 and 19,524 need the same ennän even though one source inserts a space. Preserve both layouts.

[Sixteen comparison leads](review-16-20/comparisons.tsv) fall outside these batches. They do not add reviewed sentences or findings to these totals. Source repairs are limited to potentially misleading training signals. A faithful mapping of an unusual spelling alone did not trigger a repair.

## Follow-up

The [saved screen](near-duplicates-after-15/candidates.tsv) contains 715 candidate pairs from the batch 15 boundary. No pair was removed on that basis. Remind the user and repeat the screen on the full current export once the last sentence has been reviewed.

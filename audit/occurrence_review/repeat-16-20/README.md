# Second review of batches 16–20

**214 flagged occurrences in 182 of 5,000 pairs.** The scan found 74 clear corrections and 140 questions. This report supersedes the [provisional review](../review-16-20/README.md). See the [checkpoint](checkpoint.json) for subsequent decisions.

[Grouped index](index.md) · [Findings with both contexts and evidence](findings.tsv) · [Sentence coverage](coverage.tsv) · [Comparisons outside this range](comparisons.tsv) · [Checkpoint](checkpoint.json) · [Input hashes and order](inputs.json)

| Batch | Export rows | Pairs | Words per side | Internal hyphens | Clear | Judgment | Newly flagged | Affected pairs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| [16](batch-16.json) | 14,995–15,994 | 1,000 | 40,705 | 541 | 14 | 29 | 30 | 36 |
| [17](batch-17.json) | 15,995–16,994 | 1,000 | 40,344 | 459 | 16 | 36 | 33 | 47 |
| [18](batch-18.json) | 16,995–17,994 | 1,000 | 40,186 | 489 | 16 | 24 | 30 | 33 |
| [19](batch-19.json) | 17,995–18,994 | 1,000 | 40,352 | 473 | 13 | 33 | 30 | 39 |
| [20](batch-20.json) | 18,995–19,994 | 1,000 | 40,177 | 448 | 15 | 18 | 21 | 27 |
| **Total** | **14,995–19,994** | **5,000** | **201,764** | **2,410** | **74** | **140** | **144** | **182** |

## What changed in the review

The initial scan flagged 66 occurrences. The [quality check](../review-16-20/quality-check.md) added four. This repeat reevaluated all 70 and found 37 more clear corrections and 107 more questions. The findings table marks the prior 70 as `rechecked` and the additional 144 as `repeat`. The latter include questions where the current form may be correct. The counts measure findings and cannot establish how many errors remain.

I read the complete pairs in order as text in small blocks, assessed words and hyphenated components in context, and recorded a note for each pair. The PDF governs spelling, with documented dataset decisions applied where relevant. I checked related stems, inflections, initials, names and language context against the wider export. The authority column gives spelling rules and precedents. External evidence supports readings or identities. Source defects entered review only where they could teach a misleading mapping or damage the pair.

The 29,516-pair export, manifest, SQLite database, PDF and dataset card matched the original input hashes. The 5,000 pairs from `sent_015402` through `sent_020439` matched the SQLite reconstruction on both sides. Export rows and word numbers start at one. Character offsets start at zero. Each batch checkpoint refers to its own row range within the shared tables.

## Accounting

A word counts once per letter run with internal hyphens, apostrophes or discretionary breaks. Arabic combining marks stay with their letters. Standalone numbers and punctuation do not add words. Alphabetic suffixes after digits count. Internal hyphens yield 204,174 components per side. Each coverage entry lists all flagged positions for that pair.

All word positions aligned. No unexplained additions, omissions, splits or joins remained between the exported sides. Three discretionary breaks disappeared inside words at 15,962 (two) and 16,960 (one). Internal punctuation also changed at 16,963 and 19,159. Source damage can still affect both sides equally. At 17,744 the misplaced boundary spans words 11–12 on both sides and counts as one finding. At 18,266 interleaved print columns raise a question about keeping the pair. Digit-like initials and similar nonword fragments are anchored to a nearby counted word, including rows 17,664, 17,702, 18,778 and 19,295. Consult the contexts and reasons for the full spans.

## Separate follow-up

The comparison table contains 30 clear flags, 34 questions and one retained reading outside this range. They add no completed sentences or findings to these totals. Overlapping comparisons should be reconciled by ID and occurrence when their rows come up. The [near-duplicate check](../near-duplicates-after-15/README.md) remains scheduled for the end of the full scan.

## Verified release

The review resolved all 214 findings and 65 comparisons. The [change log](RC01-RX01-substitutions.tsv) includes 219 edits across 195 pairs, including additional occurrences identified during discussion. The [verification record](RC01-RX01-release.json) accounts for every ID. Only `sent_018695` left the export because of interleaved columns. Its original SQLite record remains available.

The ledger uses the 29,516-pair baseline. In the 29,515-pair release, the next unreviewed pair is `sent_020440` at row **19,994**. Check hashes and locate the ID again if the release changes.

After verification the reviewer approved `Балтыйк → Baltıyq` in SQLite. The [18 pending replacements](Baltic-applied.json) use rows and offsets in the 29,515-pair release. The export still uses `Baltıyk`. Include these changes in the next requested export.

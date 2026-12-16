# Near duplicates after J08

[Side-by-side viewer](review.html) · [Review groups and differences](review.tsv) · [Counts](summary.json) · [SQLite verification](verification.json) · [Checkpoint](../checkpoint.json)

**The original scan found 1,239 near matches involving 1,889 IDs across 861 connected groups.** Each match compares two sentences. A single ID can occur in several matches. The [connected groups](components.tsv) include 749 groups of two and 112 larger groups. Transitive links alone do not establish that two records are interchangeable.

## Completed duplicate review

The [final decisions](auto-review.md) cover all remaining comparisons. The [verified export](../review-26-30/C01-J08-release.json) contains **28,841 pairs**. No SQLite records were deleted. Counts below describe the successive stages before export.

The scan used the approved SQLite readings after J08. Row numbers throughout the review refer to the previous 29,514-row training file. Use IDs to follow the same records after export. The viewer opens locally, needs no network and highlights the raw differences in both scripts. Its default group is D1.

## D1 decision

The scan, viewer and all counts below describe the snapshot before D1. [D1 decisions](D1-applied.tsv) supersede the earlier recommendation to keep both inputs. The exporter now omits one of each of the 20 reviewed pairs only when both IDs, both original source strings and the shared Latin reading still match the selection conditions. The SQLite rows and the frozen export remain unchanged. The projected release contains **29,493 pairs** after exact deduplication and D1. [Verification](D1-applied.json)

The 20 omissions also retire [five comparisons](D1-inactive-comparisons.tsv) in other groups. There are 1,214 active comparisons left across D2–D7, including all 44 in D2. The original viewer keeps those historical rows for comparison.

## D2 decision and D3 review

The [D2 decisions](D2-review.md) keep one exemplar in each of 37 whitespace groups. These 40 additional exclusions bring the projected training set to **29,453 pairs**. [Applied IDs](D2-applied.tsv) · [Verification](D2-applied.json)

The 44 D2 comparisons are resolved and [12 comparisons in other groups](D2-inactive-comparisons.tsv) become inactive. That leaves 1,158 comparisons across D3–D7. The [D3 queue](D3-queue.tsv) groups the 413 active comparisons into 328 families. The final column identifies previously selected D2 exemplars. Preserve these selections when considering later exclusions.

The [original D3a proposals](D3a-review.md) are historical. The later instruction to favor noisier exemplars applies to D3a and the rest of D3–D7. [Selections](auto-applied.tsv) · [Every comparison](auto-comparisons.tsv)

## Exact duplicates and release impact before D1

- All 29,514 original IDs matched the frozen export with the 160 approved span changes applied to 155 pairs. Every other character matched. Each complete pair was checked against the live conversion in memory. No export or manifest was generated.
- Of 29,884 annotated SQLite records, 327 are non-Tatar and four have existing layout exclusions. Of the 29,553 eligible records, 40 repeat an earlier exact pair. There are zero identical sources with different targets. The projection before D1 was **29,513 pairs**.
- [Exact repeats](exact-duplicates.tsv) include 39 already collapsed in the frozen export. The only new one is **6,752** (`sent_007074`) and **16,477** (`sent_016893`). Restoring `Қаутскийның` to `Каутскийның` removed the last source difference. Both records remain in SQLite. The normal export keeps the earlier ID.
- The [prior scan](../near-duplicates-after-30/README.md) was reproduced exactly by stable ID, distance and match labels. All 1,240 pair relationships still exist before exact deduplication. Seven touch edited records. Five changed distance or match labels, and two kept both. [Before and after](changes.tsv) shows each difference. The [complete comparison](candidates.tsv) includes the one newly identical pair, its status and projected row numbers.

## Review order

Each surviving pair is assigned to exactly one group. D7 takes priority when the digit runs differ. All other rows are classified in table order. The counts in the independent tests below can overlap.

| Group | Reason for review | Pairs | Example in the frozen export |
| --- | --- | ---: | --- |
| D1 | Identical Latin text | 20 | 1,513 / 17,369 · расчётларны and расчетларны |
| D2 | Only whitespace differs in both fields | 44 | 921 / 7,185 · ас тында and астында |
| D3 | Punctuation, layout or case after excluding D1, D2 and D7 | 417 | 13,268 / 26,153 · dash after Йөз |
| D4 | Only ж / җ and corresponding j / c | 54 | 1,424 / 8,200 · житәкчесе and җитәкчесе |
| D5 | One other normalized source edit | 163 | 15 / 504 · е and ә |
| D6 | Two to six other normalized source edits | 370 | 24,032 / 27,606 · Кадыбаш and Касай |
| D7 | Different digit runs | 171 | 3,287 / 25,346 · 1950 and 1952 |

**Original screening guidance.** Keep exact-pair deduplication in the exporter. Check changes of meaning before any consolidation. In particular, dates, places, names and legal references can differ even in nearly identical templates. No similarity threshold alone authorizes deleting a row. If splitting the data for evaluation, consider keeping related rows in the same split to limit leakage.

### D1 · identical Latin text

The [D1 proposals](D1-proposals.tsv) include both full sources, their common Latin text and the original proposal. See the [final choices](D1-applied.tsv) for the retained source in each pair. The [review index](review.tsv) records the literal differences. The 20 comparisons involve 40 different records. Each preserves a source variation. Suggested discussion groups follow.

| Source variation | Row pairs | Examples |
| --- | --- | --- |
| ё / е | 1513–17369, 4948–18280, 16723–29080 | расчёт, шахтёр, заём |
| Mixed scripts, input artifacts or alternate letter forms | 204–2692, 2030–6364, 2360–6691, 2844–12024, 4742–14783, 9612–20095, 10575–22129, 11356–28235 | һәp / һәр, су / cy, Кызыл / Қызыл |
| Labels, numerals and acronyms | 4264–10112, 4847–17555, 27234–28288 | Cyrillic and Latin column labels, ХХ / XX, СССР / CCCP |
| Other spelling variants | 2250–23698, 7109–9875, 9361–16062, 11088–13734, 15890–24572 | экспансияне / экспанцияне, йылы / елы, балигъ / балигь |
| Soft hyphen | 24279–27764 | Discretionary break in турында |

### Conversion consistency

Among the projected records, 463 pairs have identical casefolded source letters and digits. They form 364 groups involving 772 records. All 463 also match on normalized Latin text. The one earlier disagreement at 13,268 / 26,153 was resolved by the approved C07 repair. One normalized match, 12,993 / 15,960, has `3.1` versus `31` in an article reference. It belongs to D7 because stripping the dot hides a potentially meaningful distinction.

For each of the 1,239 comparisons, remove discretionary soft hyphens, tokenize Unicode alphanumeric runs in each script, assert corresponding counts and align identical source runs in sequence. Of 50,291 aligned comparisons containing letters, [none had conflicting Latin forms](aligned-conflicts.tsv). These counts include repeated comparisons within groups. This test checks unchanged, aligned material. It cannot certify different source words, unmatched segments or the intended spelling of OCR damage. This is a similarity screen, without additional sentence-review credit.

## Reproduction

Run from the repository root with this checkpoint, the pre-export files in the release record’s baseline backup folder and the verified SQLite snapshot. The scripts write only audit outputs in this folder. Run them in order.

```sh
.venv/bin/python -B audit/occurrence_review/near-duplicates-after-J08/snapshot.py
.venv/bin/python -B audit/occurrence_review/near-duplicates-after-J08/scan.py
.venv/bin/python -B audit/occurrence_review/near-duplicates-after-J08/viewer.py
```

[Snapshot verification](snapshot.py) uses a read-only connection and records hashes for inputs, ledgers and prior results. [Screening](scan.py) independently groups exact sources, identical targets, whitespace and ж / җ variants, and normalized fields. It compares all normalized source strings within six unit-cost Levenshtein edits. Seven nonoverlapping nine-character anchors per sentence ensure that at least one survives six edits. Length and position may each drift by up to six characters. The bounded distance routine matched full dynamic programming on 4,000 deterministic generated pairs. [Grouping](groups.py) rechecked all reported distances using independent banded dynamic programming. [Viewer generation](viewer.py) also runs the grouping step. The [scan totals](scan.json) record the filter counts. The release check reconciled both fields and the order of every surviving ID against the projection.

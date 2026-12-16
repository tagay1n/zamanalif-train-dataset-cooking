# Completed near-duplicate review after J08

The user delegated selection of the remaining duplicates and expressed a preference for noisier exemplars. D1 and D2 were already approved. Their preferred IDs remain in the projection. The new decisions supersede the D3a proposal. All row numbers refer to the original 29,514-line export.

| Group | Comparisons | Same passage | Preserve differences | Additional exclusions |
| --- | ---: | ---: | ---: | ---: |
| D3 · punctuation, layout and case | 413 | 413 | 0 | 345 |
| D4 · ж / җ | 52 | 52 | 0 | 47 |
| D5 · one other edit | 159 | 128 | 31 | 112 |
| D6 · two to six edits | 365 | 97 | 268 | 86 |
| D7 · digit runs | 169 | 22 | 147 | 22 |
| **Total** | **1,158** | **712** | **446** | **612** |

The 712 same-passage comparisons involve 1,149 IDs in 537 groups. Each group has a direct comparison between every pair of members. Each omitted ID is assigned directly to one surviving ID. The last column counts those links only.

A second scan of the projected 28,841 pairs examined 202,127 candidate comparisons. It found exactly the [380 retained near matches](auto-retained.tsv) expected from the 446 distinct comparisons after removing redundant variants. None have identical sources, identical targets, whitespace-only differences or just ж / җ and j / c. The one normalized match is the legal reference `3.1` versus `31` at rows 12,993 and 15,960. The screen covers the original matching tests and normalized source distances up to six edits.

## Selection policy

The review compared the actual differences in the two scripts. Punctuation, spacing, case and editorial noise were considered together with the surrounding words. I treated recognizable OCR, transcription and spelling variants as duplicate passages when the conversion followed the printed variant. I preserved different or uncertain identities, word choices, grammatical readings, measurements, dates, legal references and numbering. The distinction between OCR and intentional variation is a judgment call.

Within duplicate groups, previously selected D1 and D2 records had priority. I generally favored the variant with more spelling noise, including ж for җ, mixed alphabets and missing diacritics. For layout choices I used rare word fragments, mismatched quotation marks, unusual spacing, broken words, escaped punctuation and ASCII punctuation as signs of noise. Comparable candidates favored the earlier row. These choices select an existing pair with its own target intact. No source was combined with another row’s target.

- Row 116 retains both breaks in `шөгыль- ләнде` and `җыен- тыклары`. Row 4,421 keeps the mixed quotes in `"Асар”ның`.
- Row 26,153 retains the missing dash after `Йөз` and the corrected plural. Row 1,748 keeps the earlier name repair.
- Row 4,685 keeps the page marker inside a line-broken word. It appears at the same break in the Latin text. The 22 numeric exclusions involve apparent layout or item markers, footnote typography, leading zeros and equivalent printed forms. The separate readings `3¹`, `3.1` and `31` survive, as do the provisions `3.2.1` and `3.3.2.1`.
- Rows 24,032 and 27,606 preserve different places, Кадыбаш and Касай. Different dates such as 1950 and 1952 also survive.

## Verification and release

[All decisions](auto-comparisons.tsv) give both original IDs and their final representatives. [Exclusions](auto-applied.tsv) give the 612 direct selections, differences in both scripts and SHA-256 digests. The [export filter](../../../src/tatar_preannotator/reviewed_duplicates.py) applies each [new selection](../../../src/tatar_preannotator/_duplicate_variants.py) only if both IDs survive exact deduplication and both complete source and target pairs match the recorded digest. There is no general similarity rule in the exporter.

The prior release had 29,514 rows. One new exact repeat, 20 D1 omissions, 40 D2 omissions and 612 new omissions leave **28,841 rows**. The exporter counted 40 exact repeats in SQLite, including 39 already collapsed in the frozen release. The 672 reviewed exclusions are counted separately.

Of the 155 IDs with 160 approved edits, 154 IDs and 159 edits remain in the projection. D2 already excluded row 921 (`sent_001059`). Row 7,185 retains the same corrected `general-adyutantlar` with `астында` intact. The D3–D7 exclusions remove no further edited IDs.

[Verification record](auto-applied.json) · [Checkpoint](../checkpoint.json)

The [installed release](../review-26-30/C01-J08-release.json) matched the projection. The following check uses the previous export, manifest and dataset card from the baseline backup folder. Omitting `--live` checks the frozen export and approved edits without repeating SQLite conversion. Neither mode creates an export.

```sh
.venv/bin/python -B audit/occurrence_review/near-duplicates-after-J08/verify_filters.py --live
```

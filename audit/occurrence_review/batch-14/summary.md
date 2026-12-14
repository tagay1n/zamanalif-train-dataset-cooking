# Batch 14 occurrence review

Reviewed **1,000 sentence pairs in export rows 12,998–13,997**, from `sent_013392` through `sent_014398`. The [five input hashes](inputs.json) matched batch 13 at the start and again at completion. The 29,546-pair export is ordered by retained sample ID. All 1,000 source texts and reconstructed targets matched SQLite. Only audit records changed.

## Coverage

The [coverage log](coverage.tsv) accounts for **40,362 source words and 40,362 target words** in order. An internally hyphenated word counts once. Both sides of all **535 internal hyphen boundaries** were checked. Initials, individual letters, abbreviations and separated fragments count as words. Digits and punctuation were checked separately.

No conversion split, joined, omitted or added a word. No alignment questions remain. Source damage carried through to the target in several places. Examples include the split `нәти- җәсендә` in 13,589 and the fused `елардабашлангыч` in 13,688. The [numeric and symbol spans](numeric_spans.tsv) include the apparent page number between words in 13,935. The same number appears in both fields.

The [soft hyphen record](soft_hyphens.tsv) accounts for 80 discretionary breaks. The target drops 77 inside 40 words across rows 13,550, 13,578 and 13,789. Three remain together before a dash in 13,870, marked with three vertical bars and no word number. Each source offset is zero-based.

## Findings for joint review after batch 15

The [findings](findings.tsv) cover **383 occurrences across 241 pairs**. The 27 clear corrections in 22 pairs include 25 proposed target changes and two source-only repairs in 13,218 and 13,515. Three of the 25 target changes also call for replacing Latin P with Cyrillic Р in the source. Of the 356 judgment calls in 226 pairs, 324 concern source text or layout in 202 pairs. Seven pairs have both clear and unresolved findings.

| Group | Clear | Judgment |
|---|---:|---:|
| Initials and symbols | 6 | 3 |
| Glides | 6 | 2 |
| Russian wording | 5 | 4 |
| Script confusion | 5 | 5 |
| Stem consonants | 2 | 1 |
| Names | 1 | 10 |
| Omitted ё | 1 | 6 |
| Apostrophes | 1 | 0 |
| Stem and suffix | 0 | 1 |
| Source and layout | 0 | 324 |
| **Total** | **27** | **356** |

- Two instances of `га` in 13,061 measure hectares. Both need `ga`. In 13,722 the explicit expansion of КУП starts with кече, supporting K. The expansion of ГМЧ suggests Ğ, while the [card](../../../DATASET_CARD.md#L524) records GMÇ. Review both alongside 24,997.
- In 13,578 the soft breaks interrupt әү. Compare `däwläti` at 13,078, `tüläwlär` at 13,085 and `tüläwgä` at 2,314. Each finding preserves the exact source characters.
- Russian glosses, titles and inflected forms account for five clear changes, including `Kazanskiye` in 13,327. The singular officeholder in 13,712 keeps `Komanduyuşçie` under the [contextual decision](../../../DATASET_CARD.md#russian-wording-inside-tatar-prose).
- In 13,989 the [parallel December report](https://www.soldat.ru/doc/sovinfburo/1943/1943_12.html) gives Рёвовка in the same list. This supports `Ryovovkanı` under the [omitted ё rule](../../../DATASET_CARD.md#L168). The same evidence supports the existing readings of Золатаревканы and Федоркины.

Finding numbers refer to one-based source words with zero-based character offsets. A multiword finding counts once and records its first word as the anchor. Proposed repairs and alternatives await review. Empty proposals leave the decision to the reason field. Comparisons outside this range add no coverage.

The [checkpoint](checkpoint.json) resumes at **13,998**, `sent_014399`. Batches 11–14 remain pending for joint review after batch 15.

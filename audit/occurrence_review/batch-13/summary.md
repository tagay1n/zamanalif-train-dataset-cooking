# Batch 13 occurrence review

Reviewed **1,000 pairs in export rows 11,998–12,997**, from `sent_012384` through `sent_013391`. The [five input hashes](inputs.json) match batch 12 and were checked again at completion. The export contains 29,546 pairs ordered by retained sample ID. All 1,000 sources and reconstructed targets matched the corresponding SQLite records. The review made no training changes.

## Coverage

The [coverage log](coverage.tsv) accounts for **40,480 source and 40,480 target word occurrences** in sentence order. An internally hyphenated word counts once. Both components at each of the **535 internal hyphen boundaries** were checked. Initials, abbreviations, individual letters and separated fragments count as words. Numbers and punctuation were checked separately.

No conversion added, omitted, split or joined a word. Row 12,441 dropped [three soft hyphens](soft_hyphens.tsv) inside words, with 44 words on each side. No alignment questions remain. Examples of pre-existing breaks include `мәк` and `тәпләр` across a newline in 12,680. Row 12,934 has several fused source words and a likely Cyrillic З in place of a digit. [Numeric spans](numeric_spans.tsv) record exact offsets for five proposed repairs involving numbers or Roman numerals.

## Findings for review after batch 15

The [findings](findings.tsv) cover **360 occurrences in 236 pairs**. Clear corrections affect 23 pairs and judgment calls affect 220 pairs. Seven pairs contain both. Of the 329 judgment calls, 313 concern the source or layout in 207 pairs. The other 16 concern spelling or pronunciation.

| Group | Clear | Judgment |
|---|---:|---:|
| Script confusion | 11 | 0 |
| Russian wording | 9 | 0 |
| Stem consonants and vowels | 3 | 4 |
| Initials | 2 | 0 |
| Learned stems | 2 | 0 |
| Names | 1 | 6 |
| Omitted ё | 1 | 5 |
| Stem boundary | 1 | 0 |
| Letter references | 1 | 0 |
| Vowel glides | 0 | 1 |
| Source and layout | 0 | 313 |
| **Total** | **31** | **329** |

- Five difficulty labels in 12,392 share the same reading. The [exam specification](https://rcmko.ru/wp-content/uploads/2025/11/GIA-11_Kod_82_Spetsifikatsiya_2026.pdf#page=8) associates Н with нигез. Each printed Latin H is recorded separately for proposed Н → N.
- The [Russian wording decision](../../../DATASET_CARD.md#russian-wording-inside-tatar-prose) supports `predstavivşiye` for представившие in 12,853. In 12,833 the municipal reference `400/Бк/к` already follows the separate decision to keep `Bk`.
- In 12,979 the ballot box is the same noun as in 12,509. The [card’s stem rule](../../../DATASET_CARD.md#L191) supports `yaşçigı` with the printed г and ы. The [Academy example](../../../tests/antat_gold_reference_cases.py#L4746) differs. Check the related form at 20,848 when reviewing this family.
- Check 12,499 as a whole before acting on its 16 potential source repairs. The place name Әлдермеш interrupts the word for money. The incomplete first clause in 12,793 also needs comparison with the original.

Finding positions are one-based word numbers with zero-based character offsets. For spans including adjacent numbers or punctuation, the word number identifies the anchor. Proposals in judgment rows give options for discussion. Empty proposals indicate that a reliable replacement was unavailable. Comparisons outside this batch do not extend coverage.

The [checkpoint](checkpoint.json) resumes at row **12,998**, `sent_013392`. Batches 11–13 remain pending for joint review after batch 15.

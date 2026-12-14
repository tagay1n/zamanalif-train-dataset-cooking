# Batch 8 occurrence review

Reviewed all **1,000 sentence pairs** in export rows **7,000–7,999**, from `sent_007325` through `sent_008341`. The [input hashes](inputs.json) matched batch 7 at both checks. The 29,550 records remain ordered by ascending ID. Each source matched its SQLite sample, and the stored annotations, decisions and manifest policy reproduced all 1,000 targets.

## Coverage and alignment

The [coverage log](coverage.tsv) accounts for **40,501 source and 40,501 target word occurrences** and **619 internal hyphen boundaries**. Initials and words in other scripts count. Each internally hyphenated word counts once, with its components checked individually. Numerals, including the superscript in row 7,937, and punctuation were checked separately.

No words were added, lost, split or joined during conversion. The [71 discretionary breaks](soft_hyphens.tsv) removed inside words comprise 70 across 35 words in 7,652 and one inside Әндиҗаннан in 7,961. All other separators matched. Existing source breaks and joins are documented in coverage, including `үз- 236 ләренең` in 7,197 and `мөмкинГади` in 7,953. No alignment questions remain.

## Findings pending review

The [ledger](findings.tsv) records **124 occurrences across 93 pairs**. Clear corrections affect 50 pairs, judgment calls affect 48, and five pairs have both. Word numbers are one-based. Character offsets are zero-based. The [numeric spans](numeric_spans.tsv) locate six potential repairs where words alone do not describe the change, including the initial before Рәмиев and the temperature printed as IK. These spans are already counted in the ledger.

| Group | Clear | Judgment |
|---|---:|---:|
| Russian phrases and titles | 18 | 2 |
| Vowels and glides | 12 | 5 |
| Stem consonants and endings | 10 | 4 |
| Initials and symbols | 6 | 8 |
| Source and layout | 5 | 25 |
| Names and places | 4 | 6 |
| Hamza and softness | 4 | 2 |
| Omitted ё | 3 | 8 |
| Consonant clusters | 1 | 1 |
| **Total** | **63** | **61** |

- In 7,913, the two glosses of мәсләк repeat the construction in 2,625. Both take Russian endings, giving `mirovozzreniye, ideologiya`. In 7,854, the Tatar plural remains `ideologiälär`.
- Row 7,652 needs `buença → buyınça` three times. The three forms of статья in the same row already follow the decision on discretionary breaks.
- In 7,553, [the award record](https://www.nrf.ac.za/about-us/nrf-awards/2023-2/2023-a-rated-researchers-1st-rating/professor-koop-lammertsma/) identifies Koop Lammertsma. The dative of Куп gives `Kupqa`. The village in 1,067, 3,619 and 5,158 keeps `Kupka`.
- In 7,799, `асфальтта → asfalʼta` follows the treatment of `вольтта` in 247. In 7,718 and 7,995, the apostrophe marks softness on the final t itself. Whether §65 reduces that t before a suffix starting with t remains open.
- In 7,451, a [municipal notice](https://pravo.tatarstan.ru/file/npa/2026-04/1824825/npa_1824826.pdf#page=2) supports house number `3а` for `За`. The spelling of the village name remains a separate question. In 7,882, the sudden shift after осталык may signal interleaved source text.

Only audit records changed. Hold batches 6–8 for review after batch 10. The [checkpoint](checkpoint.json) resumes at row **8,000** (`sent_008342`) on explicit request.

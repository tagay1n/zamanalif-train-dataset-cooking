# Batch 15 occurrence review

Reviewed **1,000 sentence pairs in export rows 13,998–14,997** from `sent_014399` through `sent_015401`. The [input hashes and ordering](inputs.json) match batch 14 and remained unchanged on completion. The export has 29,546 retained pairs ordered by sample ID. All 1,000 source texts and reconstructed targets matched their SQLite records in a read-only check.

## Coverage

The [coverage log](coverage.tsv) accounts for **40,757 source and 40,757 target word occurrences** in order. A compound counts once, with both sides of each of the **549 internal hyphen boundaries** checked. Initials, abbreviations, single letters and separated fragments count as words. The check also compared digits, punctuation and whitespace.

No conversion split, joined, omitted or added a word. The only discretionary breaks were [three soft hyphens](soft_hyphens.tsv) removed within words at 14,589. The output preserved the source's split and fused forms, including `бәке- пәке` at 14,860 and both instances of `Буревестникавыл` at 14,976. The [numeric spans](numeric_spans.tsv) record exact positions where a suspected source error involves digits. No alignment questions remain.

## Findings

The [findings](findings.tsv) record **457 occurrences in 269 pairs**. The 16 clear corrections affect 13 pairs. The 441 questions affect 260 pairs. Four pairs have both. Of the questions, 416 concern source text or layout in 243 pairs. A proposed source repair remains conditional on checking the original. No corrections have been applied.

| Group | Clear | Judgment |
|---|---:|---:|
| Russian wording | 6 | 1 |
| Initials and symbols | 3 | 4 |
| Stem consonants | 3 | 2 |
| Stem and suffix | 2 | 0 |
| Names | 1 | 7 |
| Omitted ё | 1 | 2 |
| Script confusion | 0 | 5 |
| Glides | 0 | 4 |
| Source and layout | 0 | 416 |
| **Total** | **16** | **441** |

- The [Russian context decision](../../../DATASET_CARD.md#russian-wording-inside-tatar-prose) applies to glosses at 14,086 and 14,621, a Russian clause at 14,279, the conference title at 14,531, the second революция at 14,703 and the [program title](https://pravo.tatarstan.ru/file/npa/2024-11/1514987/npa_1514988.pdf#page=3) at 14,996. Compare 12,350 for the same program and 6,022 for a standalone park name.
- At 14,930 three plot areas require `га → ga` from гектар. Compare 13,061. The dative after СССР in 14,975 keeps `ğa`, with spacing open to review.
- Both crying verbs in 14,129 and `иглан` in 14,700 need `ğ`. The title suffix in 14,575 starts with `e`. In 14,686 the addressee is [С.С. Кравцов](https://edu.gov.ru/press/2090/ministrom-prosvescheniya-rossiyskoy-federacii-naznachen-ss-kravcov), giving `Kravtsovqa`.
- The [profile of Флёра Сафиуллина](https://kpfu.ru/portal/docs/F_207238561/Tatarica_1_10__2018.pdf#page=170) supports `Flyora` at 14,133. The [experimental field](https://agronom.info/breeder/fgbnu-yershovskaja-osoz-niish-yugo-vostoka) at 14,963 takes `Yerşov`. Other names with uncertain readings remain open.
- In 14,978 nine suspect spans share a pattern of л for д. In 14,893 a [parallel prayer](https://moscmc.ru/wp-content/uploads/2022/06/tatar_liter_molit.pdf#page=10) supports a clipped opening. Both problems originate on the Cyrillic side.

Word numbers are one-based and character offsets are zero-based. A multiword finding counts once and records the first word as its anchor. An empty proposal means the evidence or intended repair remains open. Comparison rows outside the range do not add coverage.

## Joint review of batches 11–15

All five sets of inputs match. The counts below reconcile the coverage and findings files with each checkpoint and the export IDs.

| Batch | Export rows | Pairs | Source words | Clear | Judgment |
|---|---|---:|---:|---:|---:|
| [11](../batch-11/findings.tsv) | 9,998–10,997 | 1,000 | 40,833 | 25 | 154 |
| [12](../batch-12/findings.tsv) | 10,998–11,997 | 1,000 | 40,731 | 33 | 269 |
| [13](../batch-13/findings.tsv) | 11,998–12,997 | 1,000 | 40,480 | 31 | 329 |
| [14](../batch-14/findings.tsv) | 12,998–13,997 | 1,000 | 40,362 | 27 | 356 |
| [15](findings.tsv) | 13,998–14,997 | 1,000 | 40,757 | 16 | 441 |
| **Total** | **9,998–14,997** | **5,000** | **203,163** | **132** | **1,549** |

The 132 clear findings affect 108 pairs. The 1,549 questions include source and layout issues and affect 997 pairs. In total 1,079 distinct pairs have findings. No alignment questions remain across the five batches.

The [batch checkpoint](checkpoint.json) and [shared checkpoint](../checkpoint.json) stop for review before **14,998**, `sent_015402`. Recheck the export and retained IDs if review changes the inputs.

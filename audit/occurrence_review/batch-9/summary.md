# Batch 9 occurrence review

Reviewed **1,000 pairs in rows 8,000–8,999**, from `sent_008342` through `sent_009349`. All five [input hashes](inputs.json) matched batch 8 at the start and end. The export contains 29,550 pairs in ascending sample ID order. Row numbers count physical JSONL lines starting at one. All 1,000 source texts matched the corresponding SQLite records, and the saved annotations, decisions and export policy reproduced the targets.

## Coverage and alignment

The [coverage log](coverage.tsv) accounts for **40,447 source and 40,447 target word occurrences**, including initials and words in other scripts. Hyphenated words count once each. Their components were reviewed across **588 internal hyphen boundaries**. Numerals, including superscripts, and punctuation were checked separately.

No conversion added, omitted, split or joined a word. All separators matched and there were [no discretionary hyphens](soft_hyphens.tsv). The coverage notes distinguish existing source breaks and joins from changes during conversion. For example, 8,843 keeps three spaced breaks and 8,921 marks syllables spoken separately. The apparent join in `бурычлыКозлар` at 8,624 remains a source question. No alignment questions remain.

## Findings pending review

The [findings ledger](findings.tsv) records **100 occurrences in 86 pairs**. Clear corrections affect 40 pairs and judgment calls affect 48. Rows 8,230 and 8,702 have both. Word numbers start at one and offsets start at zero. The [four numeric spans](numeric_spans.tsv) supply the complete source and target boundaries for proposed letter and digit repairs. They are already included in the counts.

| Group | Clear | Judgment |
|---|---:|---:|
| Initials and symbols | 11 | 2 |
| Russian phrases and titles | 9 | 0 |
| Stem consonants and endings | 9 | 12 |
| Names and places | 5 | 16 |
| Omitted ё | 4 | 7 |
| Vowels and glides | 4 | 3 |
| Hamza and softness | 3 | 0 |
| Source and layout | 0 | 15 |
| **Total** | **45** | **55** |

- Rows 8,038 and 8,495 both need `aktivraq` for the comparative `активрак`. In 8,222 all three spellings of the community term need stem `cämağät`. In 8,777 the same word and historical context as C17 at 2,550 support `мәглүматларны → mäğlümatlarnı`.
- At 8,897 the Russian gloss after `түбәнге аң` calls for `Podsoznaniye`. In 8,840 the construction `социаль пособие күләмен` is Tatar and keeps `posobie`.
- The play at 8,436 and the historical account at 8,746 identify Mullanur directly. [Azatlıq](https://www.azatliq.org/amp/746367.html) supports `Waxitov`. The farm in 8,929 gives only a surname.
- At 8,230 the denominator `сәг.` needs `säğ.` as in 3,962. The numerator differs from the parallel text at 13,466. The [unit definitions](https://www.iaea.org/sites/default/files/duserbiamont.pdf#page=183) help identify the quantities. The card explicitly lists `мкЗв → mkZv`. Whether to repair the numerator and whether to use `Bq` for `Бк` are separate decisions.
- The [verse at 8,702](https://quran.com/ar/al-maidah/3/translations/ja-ryoichi-mita) supports the internal hamza in `äl-Maʼidä`. The suspected letter З for digit 3 is a separate proposed source repair.

Only audit records changed. Batches 6–9 are pending discussion after batch 10. The [checkpoint](checkpoint.json) resumes at row **9,000** (`sent_009350`) on explicit request.

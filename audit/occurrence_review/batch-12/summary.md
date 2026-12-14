# Batch 12 occurrence review

Reviewed **1,000 pairs in rows 10,998–11,997**, from `sent_011374` through `sent_012383`. All five [input hashes](inputs.json) match batch 11 and were verified again at completion. The export has 29,546 rows. All 1,000 source texts and reconstructed targets matched the corresponding SQLite records.

## Coverage

The [coverage log](coverage.tsv) accounts for **40,731 source and 40,731 target word occurrences** in order. Internally hyphenated words count once. Components on both sides of all **570 internal hyphen boundaries** were checked. Initials, abbreviations, mixed scripts and separate word fragments count as words. Digits, superscripts and punctuation were checked separately.

No conversion added, omitted, split or joined a word. Row 11,657 drops [five discretionary hyphens](soft_hyphens.tsv) inside words. The source and target both have the same 50 words. Other layout problems already appear in the source. In 11,308 a page number interrupts the verb on both sides. In 11,568 a line break separates `турыдан` from `гуры`. The proposals to restore `сызландырып → sızlandırıp` and `турыдан-туры → turıdan-turı` need editorial review.

## Findings for review after batch 15

The [findings](findings.tsv) cover **302 occurrences in 194 pairs**. Clear corrections affect 26 pairs and judgment calls affect 172 pairs. Four pairs have both. Of the 269 judgment calls, 228 concern the source or layout in 143 pairs. The other 41 concern readings, letters or spelling.

| Group | Clear | Judgment |
|---|---:|---:|
| Script confusion | 9 | 3 |
| Names | 6 | 15 |
| Stem consonants, endings and boundaries | 5 | 2 |
| Initials | 4 | 6 |
| Learned stems | 4 | 1 |
| Russian wording | 3 | 3 |
| Omitted ё | 2 | 3 |
| Letter references | 0 | 8 |
| Source and layout | 0 | 228 |
| **Total** | **33** | **269** |

- In 11,003 the expanded Russian wording supports `upravleniye`. In 11,971 the Tatar possessive in `Собраниесе → Sobraniese` supports compact `ie`.
- Both instances of `микрозаемнар` in 11,531 take `mikrozayomnar` by comparison with the same noun in 3,434, 4,935 and 7,087. In 11,989 the anniversary is named twice, supporting `Oktyabrınıñ` with the same k as `Oktyabrʼ`.
- In 11,912 the [author’s patronymic](https://sptatar.com/b-shir-f-rit/) is Кәрим улы. Both citations should use `F.K.`. In 11,943 the [library address](https://kitap.tatar.ru/ru/site/42317959-20/news/342287/) supports the house number `3нче → 3nçe`.
- In 11,988 six instances of `БГ дан` and three of `БГ га` contrast with joined `бгдан`. The printed gaps also occur in 1,485. Review whether to join both fields under §67 or keep the printed spaces. Each occurrence has its own record.
- In 11,515 the same pair prints both `тәжрибәсен` and `тәҗрибәсен`. Their targets preserve the distinction. The former spelling also occurs in 11,958. A decision about the source spelling should take the historical variants into account.

The TSV files use one-based word numbers and zero-based character offsets. Multiword findings use the first word as their anchor. The [numeric spans](numeric_spans.tsv) give exact offsets on both sides. Quoted fields may contain line breaks. Blank proposals indicate insufficient evidence for a replacement.

No corrections were applied. Comparisons outside this range did not advance coverage. The [checkpoint](checkpoint.json) resumes at row **11,998**, `sent_012384`.

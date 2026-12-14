# Batch 7 occurrence review

Reviewed **1,000 pairs** in physical export order, rows **6,000–6,999** (`sent_006309` through `sent_007324`). All 29,550 export rows remain in ascending ID order. The [input hashes](inputs.json) for the export, manifest, SQLite database, PDF and dataset card matched batch 6 at the start and end. All 1,000 sources matched SQLite. Applying the manifest policy to the stored annotations and reviews reproduced all 1,000 targets.

## Coverage and alignment

The [coverage record](coverage.tsv) accounts for **40,571 source and 40,571 target word occurrences**. Each run of letters includes its internally hyphenated components. Initials and words in other scripts count. Both sides of all **575 internal hyphen boundaries** were checked individually. Numbers and punctuation were checked separately.

No words were omitted, added, split or joined during conversion. Four [discretionary breaks](soft_hyphens.tsv) in row 6,566 and one in 6,672 disappeared inside words. All other separators matched. No alignment questions remain.

## Findings pending review

The [findings ledger](findings.tsv) records **110 occurrences in 91 sentences**. Clear corrections affect 45 sentences and judgment calls affect 49. Three sentences have both. The ledger includes source and target context, suggested readings where supported, reasons, spelling authorities and external evidence. Each word number is one-based and each character offset is zero-based.

| Group | Clear | Judgment |
|---|---:|---:|
| Russian phrases and titles | 15 | 1 |
| Stem consonants and endings | 11 | 6 |
| Names and places | 10 | 10 |
| Source and layout | 6 | 15 |
| Initials and symbols | 5 | 8 |
| Omitted ё | 3 | 9 |
| Vowels and glides | 2 | 4 |
| Hamza and softness | 1 | 3 |
| Consonant clusters | 0 | 1 |
| **Total** | **53** | **57** |

- Row 6,237 uses `Tyurkologiä institutınıñ` in Tatar. In row 6,573, the agreeing Russian adjective in the journal title `Советская тюркология` supports `Sovetskaya tyurkologiya`. The following Tatar word `журналы` falls outside the title.
- Rows 6,188, 6,720 and 6,864 share the printed stem `курсәт-`. The proposals keep the printed у and restore initial k, following the prior decision at row 1,396. In row 6,989 a markup break inside `сәр*-*катибе` likewise calls for reading the whole word and keeping `sär*-*katibe`.
- Row 6,902 identifies the same astrophysicist as row 4, supporting `Syunyayev`. Rows 5,020 and 6,923 repeat the street name `Королев` without identifying its namesake. The choice between `Korolev` and `Korolyov` stays open.
- In row 6,957 the two equations, plane label and ordinate definition support three changes from `u` to `y` and one from `Oxu` to `Oxy`. The damaged notation in rows 6,171 and 6,197 remains uncertain.
- Row 6,736 preserves the source join `барГиде` as `barGide`. The repeated line and a [published quotation](https://bulpolit.enu.kz/index.php/main/article/download/494/360/2176#page=4) support splitting it to `бар иде` and `bar ide` on both sides. In row 6,789 the [school directory](https://edu.tatar.ru/n_chelny/page1588.htm/page2906719.htm) supports replacing the letter pair `б` and `b` with school number 6.

The [numeric spans](numeric_spans.tsv) locate eight passages covered by six ledger entries. Row 6,687 groups three possible folio labels under one question. Rows 6,110 and 6,974 use nearby words as anchors for possible misread page markers. The verbs themselves need no change.

Only audit records were written. Hold the findings with batch 6 for review after batch 10. The [checkpoint](checkpoint.json) resumes at row **7,000** (`sent_007325`) on request.

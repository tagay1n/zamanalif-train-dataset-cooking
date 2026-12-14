# Batch 6 occurrence review

Rows **5,000–5,999** of the 29,550-pair release run from `sent_005298` through `sent_006308`. The S04 exclusion moved the last reviewed ID of batch 5 to row 4,999. All 1,000 sources matched SQLite, and the annotation and review records reproduced every target under the manifest policy. The export, manifest, SQLite database, reference PDF and card matched the [input hashes](inputs.json) at both checks.

## Coverage

The review covered **40,923 source words and 40,923 target words** in order. A word is a run of letters including any internal hyphen-linked components. Initials and other scripts count. Numbers and punctuation were checked separately. Both sides of all 726 internal hyphen boundaries were checked individually. No added, omitted, newly split or newly joined words were found. There are no unresolved alignment questions.

Row 5,733 lost three [discretionary breaks](soft_hyphens.tsv) within words. All other separators matched. The [coverage notes](coverage.tsv) account for printed breaks, joins and detached endings. For example, row 5,975 retains the joined рифматөзелеше and каләмосталыгы. In 5,983 the printed break in ав-торы falls inside автор, so the first part correctly ends in v.

## Findings pending review

There are **119 occurrences in 103 sentences**. Clear corrections occur in 50 sentences and judgment calls in 56, with three sentences in both categories. The [findings ledger](findings.tsv) gives each occurrence, both contexts, a proposed spelling where supported, a reason, the relevant spelling guidance and any external evidence. Word numbers are one-based and character offsets are zero-based. Where a question concerns a digit next to a word, the [numeric spans](numeric_spans.tsv) specify the entire passage under discussion. Those four entries are already counted below.

| Group | Clear | Judgment |
| --- | ---: | ---: |
| Names and places | 17 | 13 |
| Russian phrases and titles | 10 | 3 |
| Stem consonants and endings | 8 | 10 |
| Vowels and glides | 7 | 13 |
| Initials and symbols | 7 | 1 |
| Omitted ё | 4 | 6 |
| Hamza and softness | 2 | 1 |
| Source and layout | 2 | 15 |
| **Total** | **57** | **62** |

- Rows 5,177, 5,231 and 5,852 refer to historical Volga Bulgaria. The proposed spelling is `Bolğariä`. The modern country keeps `Bolgariä`.
- Row 5,147 has three corrections in Russian glosses, including `дорогие → dorogiye` and the pronoun `я → ya`. Both instances of я in row 5,812 introduce Tatar alternatives and keep `yä`.
- Row 5,910 retains `Sobranie` for the institution acting as the subject of Tatar prose, following J06. Row 5,791 correctly uses `sobraniye` in a Russian publication title. The correction in 5,910 concerns `властенең → vlasteneñ`.
- Row 5,960 has two instances of `сагәт → sagät`. Both call for `sağät` by comparison with the detention interval in C17, row 1,754. The printed vowels survive.
- Row 5,969 uses a Latin c in place of Cyrillic с twice. The surrounding Tatar phrases support `sabırlıq` and `süz`. Source edits would require a separate decision.
- Rows 5,510 and 5,968 use `Ğäynan` for different people named Гайнан. The question is whether to keep this consistent reading or follow printed а in `Ğaynan`. Row 5,976 has an unrecoverable mixed-script given name in the available text, so no replacement is proposed.

No corrections were applied. Hold for the review after batch 10. The [checkpoint](checkpoint.json) resumes at row **6,000** (`sent_006309`) on request.

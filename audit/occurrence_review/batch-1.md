# Batch 1 occurrence review

Export rows 1–1,000 run from `sent_000001` to `sent_001141`. Each of the 1,000 complete source and target texts matched the corresponding SQLite record reconstructed under the export manifest policy. The release contains 29,551 pairs in ascending sample ID order. [Input hashes and ordering](inputs.json)

The review covered 42,831 source word occurrences and the same number of target occurrences. Hyphenated compounds count once, with 917 internal hyphen boundaries checked. Initials and words already written together retain their source boundaries. The vocalized Arabic quotation in row 906 was checked as words with attached combining marks.

The two texts account for the same words in all 1,000 pairs. In rows 650 and 653 the target removes 73 discretionary soft hyphens inside words. Every removed mark is recorded by source offset alongside its Latin word. [Break ledger](soft_hyphens.tsv) · [Per-sentence coverage](coverage.tsv)

## Findings

Each count is a word occurrence. A sentence may contribute to more than one group. In the findings file, a suggested spelling on a judgment row is a candidate for discussion. A blank proposal means the evidence did not establish one. [All findings with sentence IDs and context](findings.tsv)

| Group | Clear corrections | Requiring judgment |
| --- | ---: | ---: |
| Arabic-derived words, religious formulas and historical titles | 14 | 15 |
| Other lexical stems and source variants | 6 | 9 |
| Personal, place and institutional names | 23 | 36 |
| Possible or established omitted ё | 5 | 1 |
| Russian glosses, quotations and inflection | 12 | 13 |
| Word boundaries, compounds and suffixes | 13 | 2 |
| **Total** | **73** | **76** |

- In row 451, four instances of standalone е after numerals represent a possessive ending. Each current `yı` should be `e`.
- Rows 830 and 931 use different separating signs in the same eight-year school compound. Row 931 twice has `sigezyıllıq`, which also fits both occurrences in row 830.
- Rows 129 and 543 name the same company. Its quoted Russian name supports `Tsentr` for `Центр` in both. Row 543 links the company’s listing.
- In row 739, four bare forms of `ляихә` have `lyäixä`, while two possessive forms have `läixäse`. The initial glide and historical hamza need one decision for all six occurrences.

Batch 2 starts at row 1,001, `sent_001142`, after an explicit request. [Checkpoint](batch-1-checkpoint.json)

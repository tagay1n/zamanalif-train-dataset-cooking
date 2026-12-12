# Batch 4 occurrence review

Export rows **3,001–4,000** cover **1,000 sentence pairs**, from `sent_003251` through `sent_004280`. The export has 29,551 rows. Its SHA-256, the manifest, SQLite database, PDF and dataset card all match batch 3. Each pair matched its source text in SQLite and the target reconstructed from the annotation and review records. [Input hashes, ordering and SQLite mapping](inputs.json)

The review covered **41,012 source word occurrences** and **41,012 target word occurrences**. Each hyphenated word counts once. The review examined the components on either side of all **757 internal hyphen boundaries**. The sentences contain no discretionary soft hyphens. All words and intervening separators align. The sentence notes identify unusual printed splits, joins, and nonword material. [Sentence coverage](coverage.tsv)

| Finding group | Clear correction occurrences | Occurrences requiring judgment |
| --- | ---: | ---: |
| Hamza and softness | 1 | 3 |
| Loan consonants | 0 | 1 |
| Names and places | 3 | 15 |
| Omitted ё | 4 | 1 |
| Russian phrases and titles | 6 | 10 |
| Stem consonants | 17 | 7 |
| Symbols and identifiers | 3 | 23 |
| Vowels and glides | 10 | 1 |
| **Total** | **44** | **61** |

- In row 3,267 (`sent_003526`), the same sentence uses симфониясе in Tatar and симфония Шуберта as a Russian gloss. The Tatar form keeps `simfoniäse`. The gloss calls for `simfoniya` under the card’s Russian-usage decision.
- In row 3,955 (`sent_004234`), мәглүм булды means “became known.” The source omits the hard sign. The recognizable stem calls for `mäğlüm`, consistent with мэгълүм in row 3,935.
- In row 3,193 (`sent_003450`), a list of names mixes scripts and ends with the printed group И. 3. The possible normalized initials are recorded individually. The digit remains outside the word count, anchored in the findings to the preceding initial.
- In row 3,907 (`sent_004183`), the full Russian office name supports `otdeleniye`. The card permits an explicit glide in quoted ние. Row 3,871 uses a loan from the same class in Tatar syntax and keeps compact `ie`.

The findings retain the sentence ID, word ordinal, zero-based source offset, source and target context, authority, and external evidence where applicable. Ordinals in the coverage file count alphabetic occurrences, including abbreviations and symbolic letter groups. An ordinal can anchor a larger source span in an initial, label, or notation containing punctuation or digits. Rows 3,193, 3,601, and 3,669 give those spans in full. [Findings by occurrence](findings.tsv)

The next batch begins at export row **4,001**, `sent_004281`. The planned findings review follows batch 5. [Batch checkpoint](checkpoint.json)

# Batch 5 occurrence review

Rows **4,001–5,000** cover 1,000 sentence pairs, from `sent_004281` through `sent_005297`. The export contains 29,551 rows in ascending eligible sample ID order. All 1,000 Cyrillic strings match SQLite, and all 1,000 Latin strings match the targets reconstructed from the annotation and review records under the export policy. The export, manifest, SQLite database, reference PDF and dataset card match their preceding hashes. [Input hashes and SQLite mapping](inputs.json)

The review accounted for **40,680 source and 40,680 target word occurrences**, including the components on either side of **623 internal hyphen boundaries**. Every source word had a corresponding target word. The coverage notes identify printed splits and joins. Row 4,464 has two instances of a straight apostrophe acting as a separating sign in об'ект. Row 4,573 preserves every fragment in export order, but the apparent interleaving of printed columns leaves the original reading order open. [Sentence coverage](coverage.tsv)

Of 76 discretionary soft hyphens, 75 disappeared inside words in rows 4,336 and 4,574. One survived between ел and a space in row 4,107. The ledger anchors it to the preceding word and gives its exact source offset. [Discretionary breaks](soft_hyphens.tsv)

| Finding group | Clear correction occurrences | Occurrences requiring judgment |
| --- | ---: | ---: |
| Hamza and softness | 1 | 5 |
| Names and places | 5 | 24 |
| Omitted ё | 3 | 3 |
| Russian phrases and titles | 9 | 20 |
| Source layout | 0 | 1 |
| Stem consonants | 15 | 3 |
| Stems and suffixes | 5 | 0 |
| Symbols and identifiers | 8 | 12 |
| Vowels and glides | 6 | 4 |
| **Total** | **52** | **72** |

- Row 4,553 prints **ком плекслы хезмәтләр**. The first fragment belongs to комплекслы and calls for `kom`. In row 4,692, the same Cyrillic word stands for sand among fire-fighting supplies and correctly gives `qom`.
- Row 4,836 uses **фракция** twice in the Russian phrase **земская фракция**. The two current forms, `fraktsiä` and `fraksiä`, both call for `fraktsiya`. The Tatar possessive **фракциясе** between them correctly gives `fraksiäse`.
- Row 4,186 uses Cyrillic **у** twice for the coordinate `y`. Row 4,609 has five separate questions about damaged source notation. In that row the parenthesized length label contains only a slash, so its finding includes the preceding word as its anchor.
- Row 4,385 spells the same woman’s name with `äü` in the dative and `äw` in the genitive. Both occurrences are open pending a common stem reading.

The ledger gives both sentence contexts, stable IDs, word ordinals, zero-based source offsets, authorities and external evidence where applicable. A judgment can concern a source glyph or an entire passage, with its position anchored to one occurrence. [Detailed findings](findings.tsv) · [Batch checkpoint](checkpoint.json) · [Five-batch review](../batches-1-5.md)

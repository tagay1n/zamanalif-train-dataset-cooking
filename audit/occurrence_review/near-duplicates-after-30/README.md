# Near-duplicate screen after the full scan

[Candidate pairs](candidates.tsv) · [Overlap with the pending review](review-overlap.tsv) · [Counts and hashes](summary.json) · [Batch 15 baseline](../near-duplicates-after-15/README.md)

All **29,514** source strings are distinct. The broad screen found **1,240 unordered pairs involving 1,891 IDs**. All 715 earlier pairs have the same distance and match categories under their stable IDs. The other 525 pairs have both IDs after sent_015401, outside the earlier screen. [No previous matches disappeared](previous_only.tsv).

| Test | Pairs |
| --- | ---: |
| Identical Latin text | 21 |
| Whitespace differences only in both fields | 44 |
| Only ж/җ and corresponding j/c variants | 54 |
| Same normalized source | 462 |
| Same normalized source and target | 461 |
| Normalized source edit distance 0–6 | 1,240 |

Counts overlap. These are candidates for discussion, not a deletion count. Digit runs differ in 171 pairs. Names and legal references can also distinguish similar texts.

## Where the screen affects decisions

* **13,268 and 26,153** are the only pair with identical normalized source but different normalized target. The split in хәсрәтл ел әрнең changes the vowel sequence on the Latin side. C07 would restore the plural. A dash and space after Йөз would still distinguish the texts.
* **24,032 and 27,606** use the same local tax template for different settlements, Кадыбаш and Касай. Keep both when reviewing the C02 place name.
* **11,356 and 28,235** have identical Latin text. The difference башҡа / башка already gives başqa on both sides. Similarly the five ё/е differences at **16,723 and 29,080** leave the Latin unchanged. Neither example requires a conversion change.
* The two pairs in the overlap file are the only candidates involving rows with findings in batches 26–30. An in-memory test replaced the exact proposed spans for all 48 clear findings in 47 rows, then compared the entire resulting pair inventory by equality. No exact duplicate pairs resulted. This test assumes all clear proposals and no judgment proposals. Repeat after any approved changes.

## Reproduction

Use the [batch 30 snapshot](../batch-30/inputs.json). Casefold Cyrillic and retain Unicode alphanumerics. For each string index nine-character anchors starting at floor(i × (length − 9) / 6) for i = 0 through 6. The shortest normalized source has 69 characters, so these anchors do not overlap. Search every position in subsequent strings within six characters of the anchor position and six characters of the indexed length. At least one of the seven anchors survives six edits. Verify each candidate on the complete strings using unit-cost Levenshtein distance with cutoff six. The bounded implementation agreed with full dynamic programming on 3,500 generated tests. Check narrow categories independently by exact grouping, removing whitespace on both sides or folding Жж to Җҗ and Jj to Cc for the corresponding tests. The literal difference columns use SequenceMatcher with autojunk disabled. Grouping and screening add no occurrence coverage.

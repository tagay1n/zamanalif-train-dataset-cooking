# Batches 6–10 review

**Review complete.** The [decision ledger](review-6-10/decisions.tsv) accounts for all 575 findings across 44 groups. Reviewers corrected 492, retained 81 and resolved two by excluding a damaged pair. No findings remain open.

After the C01–C18 release, J01–J18 and S01–S08 applied [474 approved edits](review-6-10/J01-S08-substitutions.tsv) in 355 pairs, including 245 supplemental edits. Of these edits, 452 changed the target and 197 changed the source, including 22 source-only repairs. An [already omitted SQLite duplicate](review-6-10/J18-duplicate-applied.json) received the same Y-zıyan reading as its retained counterpart.

The [verified release](review-6-10/J01-S08-release.json) contains 29,546 pairs. Compared with the C01–C18 release, 354 retained pairs changed exactly as approved and 29,192 are byte-identical. One pair was excluded and three later IDs became exact duplicates, including one edited pair. Of the 5,000 pairs reviewed in this block, 4,998 remain. Resume at `sent_010362` in row 9,998.

All **5,000 pairs** from `sent_005298` through `sent_010361` matched their SQLite records and reconstructed targets. The [batch 10 export](batch-10/inputs.json) starts this block at physical row 5,000 because [S04](review-1-5/S04-applied.json) removed one previously reviewed pair. No gaps or duplicate IDs occur in the coverage of this block. Each side contains 202,933 checked word occurrences. All five batches report zero open alignment questions.

| Batch | Findings by export row | Words per side | Internal hyphens | Pairs with findings | Clear | Judgment |
|---|---:|---:|---:|---:|---:|---:|
| [6](batch-6/summary.md) | [5,000–5,999](batch-6/findings.tsv) | 40,923 | 726 | 103 | 57 | 62 |
| [7](batch-7/summary.md) | [6,000–6,999](batch-7/findings.tsv) | 40,571 | 575 | 91 | 53 | 57 |
| [8](batch-8/summary.md) | [7,000–7,999](batch-8/findings.tsv) | 40,501 | 619 | 93 | 63 | 61 |
| [9](batch-9/summary.md) | [8,000–8,999](batch-9/findings.tsv) | 40,447 | 588 | 86 | 45 | 55 |
| [10](batch-10/summary.md) | [9,000–9,999](batch-10/findings.tsv) | 40,491 | 619 | 103 | 45 | 77 |
| **Total** | **5,000–9,999** | **202,933** | **3,127** | **476** | **263** | **312** |

## Review groups

[All 44 groups in review order](review-6-10/README.md) · [First group](review-6-10/clear.md#c01)

The ledgers count each occurrence once. The **575 findings** include repeated words, alternatives and possible source repairs. They do not imply 575 substitutions. [C01](review-6-10/C01-applied.json), [C02](review-6-10/C02-applied.json), [C03](review-6-10/C03-applied.json), [C04](review-6-10/C04-applied.json), [C05](review-6-10/C05-applied.json), [C06](review-6-10/C06-applied.json), [C07](review-6-10/C07-applied.json), [C08](review-6-10/C08-applied.json), [C09](review-6-10/C09-applied.json), [C10](review-6-10/C10-applied.json), [C11 part 1](review-6-10/C11-part1-applied.json), [C11 part 2](review-6-10/C11-part2-applied.json), [C12](review-6-10/C12-applied.json), [C13](review-6-10/C13-applied.json), [C14](review-6-10/C14-applied.json), [C15](review-6-10/C15-applied.json), [C16](review-6-10/C16-applied.json), [C17](review-6-10/C17-applied.json) and [C18](review-6-10/C18-applied.json) have been applied in SQLite and conversion code for 263 findings and 300 parallel occurrences across 501 pairs. These include 17 source repairs. The [verified release](review-6-10/C01-C18-release.json) contains exactly these [563 Latin changes and 17 paired source repairs](review-6-10/C01-C18-substitutions.tsv). The other 29,049 pairs and the manifest are byte-identical to the batch 10 baseline.

| Group | Clear | Judgment |
|---|---:|---:|
| Russian phrases and titles | 58 | 8 |
| Stem consonants and endings | 48 | 39 |
| Names and places | 45 | 56 |
| Vowels and glides | 37 | 27 |
| Initials and symbols | 34 | 20 |
| Omitted ё | 15 | 40 |
| Source and layout | 13 | 110 |
| Hamza and softness | 12 | 10 |
| Consonant clusters | 1 | 2 |
| **Total** | **263** | **312** |

- The first stage covered the clear corrections. Recurring cases include Russian title endings, the detached possessive `е`, comparative `активрак`, and the abbreviation `сәг`.
- The two readings of the singer’s surname at 8,529 and 9,332 were compared together. At 9,764 both inflections now use kombayner-.
- Source repairs are tracked separately from Latin spelling decisions. The batch ledgers show source and target context, references, word numbers and offsets. Check each batch’s numeric spans for any finding anchored to a nearby word.

[Checkpoint](checkpoint.json) · [Earlier review](batches-1-5.md)

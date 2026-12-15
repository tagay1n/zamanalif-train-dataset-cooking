# Why the initial count fell

The first pass covered the expected rows. Its findings are provisional. A targeted stem check found two missed corrections and two additional questions. This check did not repeat the full review.

## Compare the original passes

| Measure | Batches 6–10 | Batches 11–15 | Batches 16–20 before recheck |
|---|---:|---:|---:|
| Pairs | 5,000 | 5,000 | 5,000 |
| Source words | 202,933 | 203,163 | 201,764 |
| All findings | 575 | 1,681 | 66 |
| Source and layout | 123 | 1,402 | 9 |
| Other categories combined | 452 | 279 | 57 |
| Clear corrections across all categories | 263 | 132 | 35 |
| Coverage rows with context notes | 1,848 | 870 | 280 |
| Distinct lowercased source forms | 50,436 | 43,087 | 37,010 |
| Forms seen once within the block | 31,533 | 25,894 | 21,397 |
| Pairs containing муниципаль, ignoring case | 291 | 478 | 749 |

I matched coverage IDs in order against the original exports, verifying hashes against the [batch 6](../batch-6/inputs.json), [batch 11](../batch-11/inputs.json) and [batch 16](../batch-16/inputs.json) snapshots. The last three measures use those original texts with the same word counter across blocks. The source and layout row uses the ledger category, which can overlap conceptually with mixed-script issues logged under other headings. Clear counts include every category.

The source and layout count explains 1,393 of the 1,615 fewer entries. The user had narrowed OCR review to training risks. The decline from 279 to 57 outside this category is about 80%. Vocabulary repetition increased. Comparing the block 16–20 IDs with their values in the batch 11 baseline also shows prior releases changed 37 of these pairs, including 13 with source changes. Neither measure establishes how many findings to expect.

## Limitations and recheck

The latest pass used dense 25-pair images, often four per checkpoint, with an auxiliary list highlighting exact-form variation, unusual letter sequences and selected Russian endings. The auxiliary list did not systematically compare differently inflected or hyphenated forms sharing a root. The ledger verifies row and word accounting. Sparse context notes provide less evidence for how ambiguous readings were resolved. They do not measure error rates.

I reread three pairs per batch as plain text, drawn with Python Random seeded by batch number and sample over the batch's 1,000 row numbers. Rows 15365, 15475, 15487, 16419, 16529, 16821, 17120, 17180, 17672, 18039, 18688, 18798, 19697, 19735 and 19922 yielded no additional clear correction. The Greek abbreviation at 18798 was already flagged. This sample is too small to estimate missed findings.

Separately, I compared hyphen components across the full export using shared Cyrillic prefixes of four to nine letters, looking for less frequent g/ğ, k/q and v/w renderings. I checked candidate readings in context. This exploratory screen cannot detect all error types.

| Row · word | ID | Finding | Evidence |
|---|---|---|---|
| 17293 · 19 | sent_017716 | күәтләү, küätläw → qüätläw | §20 explicitly gives qüät. The verb retains the stem before -läw. See the [earlier comparison note](../../occurrence_review/review-1-5/judgment.md#L770) and the [later comparison leads](comparisons.tsv). |
| 17311 · 2 | sent_017734 | Буракаева-прозаик, Burakayeva-prozaik → Buraqayeva-prozaik | The [Bashkir broadcaster](https://bash.news/bst/salyam/133458-studiia-kunagy-zexre-burakaeva) identifies the chair as Зөһрә Бураҡаева. Apply §20 to the consonant. |
| 18145 · 7 and 14 | sent_018573 | КУКЛЕК and Куклек, QUQLEK and Quqlek | The same notice twice uses Күклек and Küklek below. A [parallel village council decision](https://pravo.tatarstan.ru/file/npa/2024-12/1545422/npa_1545423.pdf#page=1) confirms the name. Discuss preserving written у with k or restoring ү in the pair. |

[Updated queue](queue.tsv) · [Coverage and counts](../batches-16-20.md) · [Checkpoint](../checkpoint.json)

The queue now contains 37 clear and 33 judgment occurrences. Review the five batches again in smaller plain-text sections with explicit checks of derived forms and each hyphen component before treating the findings as complete. No training records changed.

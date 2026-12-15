# Near-duplicate screen after batch 15

**Rerun after completing the full occurrence scan**, using the final export and stable IDs. Discuss alongside the five-batch findings. No deletions, edits or approvals are implied.

[Candidate pairs](candidates.tsv) · [Baseline](../review-11-15/OCR-S-final-release.json) · [Checkpoint](../checkpoint.json)

Export SHA-256 `9ad7d750e0c340a016c9723d8142a02207a5522a735a18144ee58bc657d8a747`. The screen compared rows 1–14,994 with each other and with rows 14,995–29,516. The second range did not count toward sentence review. All 29,516 source strings were distinct.

| Match | Both reviewed | Across the boundary |
|---|---:|---:|
| Identical Latin | 8 | 9 |
| Only whitespace differs on both sides | 9 | 14 |
| Only ж/җ and corresponding j/c variants | 13 | 15 |
| Same Cyrillic letters and digits ignoring case | 128 | 135 |
| Normalized source distance at most six | 314 | 401 |

These are unordered pair counts. Categories overlap and several rows can belong to one group. For example, 128 normalized source matches within the reviewed range represent 122 groups and 125 subsequent records. The ж/җ test compares the whole source and target after folding Жж to Җҗ and Jj to Cc. Earlier examples at 1,424 and 8,200 differ in **житәкчесе / җитәкчесе**. Do not silently normalize names, letter labels, numbers or meaningful spellings.

To reproduce the broad screen, casefold each Cyrillic field and keep Unicode alphanumerics only. Retain pairs with Levenshtein distance 0–6, including differences in digits. Seven disjoint nine-character anchors spread across the first string provide a filter. At least one anchor survives six edits. Use shorter anchors for short sentences. Verify distance on the complete normalized strings. Compare the original strings for each narrower category independently. The difference columns show the literal changed spans in order. Match original IDs again after any release that changes the row numbers.

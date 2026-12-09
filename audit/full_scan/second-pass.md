# Independent checks on the full scan

A second pass tested what the initial word lists could miss. It added 77 occurrences involving possible omitted ё and 54 suffix flags. Dictionary matches were checked in context because the same Cyrillic spelling can have different meanings. [Findings by form](review-by-form.tsv) · [Undotted ё coverage](undotted-yo-coverage.tsv)

| Check | Coverage |
| --- | --- |
| Previously unflagged passages | Both sides of 30 complete sentence pairs were read. The sample took the lowest SHA-256 values of `rescreen-v1/` plus sentence ID from the 25,047 eligible records. [Sample and observations](second-pass-sample.tsv) |
| Month names | All 12 bare month names and their direct locatives were compared with §40. Calendar terms, street names and references to the October Revolution can have different readings. [Calendar examples](calendar-examples.tsv) |
| Alignment | All 1,217,072 indexed source and target locations were checked against the released strings, along with gaps and staged abbreviation offsets. [Verification counts](verification.json) |

These checks establish which text each flag refers to. Pronunciation, omitted hamza and the identity of names still depend on evidence for the individual word or passage. The [full audit index](README.md) leads to the decisions.

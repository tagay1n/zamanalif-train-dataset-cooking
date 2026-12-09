# Full-corpus spelling audit

The audit compared all 29,551 released pairs with the reference PDF, the dataset policy and parallel uses of each spelling. It indexed 1,217,072 occurrences. The review closed through Group 98. The later hyphen audit has a separate register of final decisions. [Dataset decisions](../../DATASET_CARD.md#deliberate-departures-from-the-reference) · [Hyphen review](../hyphen_components/README.md)

## Find the decision for a word

| Question | Where to look |
| --- | --- |
| What did the PDF actually print? | The [reference examples](pdf-printed-examples.tsv) give the printed spelling and section. |
| Why was an occurrence flagged? | Start with the [word-form summary](review-by-form.tsv), then look up its sentence ID and zero-based source offset in the [original findings](findings.tsv.gz). |
| What happened to a proposal? | The [reconciliation](group-98-reconciliation.tsv.gz) traces the original findings and comparisons. The numbered group files record decisions in review order. For Group 98, consult the [first approvals](group-98-final-approved.tsv), [discussion decisions](group-98-approved-discussion.tsv), [place-name decision](group-98-place-variant.tsv) and [final word families](group-98-last-discussion.tsv). |
| Where did an abbreviation spelling come from? | The card lists suffix-free spellings. The [staged bases](final-staged-base-coverage.tsv) and [final decisions](final-card-discussion.tsv) identify the source passages. |

## Scope and reproducibility

The reconciliation covers 9,019 primary findings and 71,488 comparison locations. Reviewers checked the 297 distinct locations in the three Group 98 approval registers against the export. An automated comparison can surface two spellings of a name even when they refer to different people. The original scan records the evidence available at the time of each proposal. [Coverage index](group-98-coverage.tsv) · [Input hashes and verification counts](verification.json) · [Second-pass checks](second-pass.md)

The local rollback snapshots were removed after publication. The archived tables describe their original inputs. To verify the current release against its SQLite database, use the [release guide](../../README.md#reproduce-the-release). The earlier discussion notes and annotation manuals are available in Git at `6a3da32`.

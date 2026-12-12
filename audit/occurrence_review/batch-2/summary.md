# Batch 2 occurrence review

Export rows **1,001–2,000**, from `sent_001142` through `sent_002205`, cover 1,000 sentence pairs and **42,008 source word occurrences**. Each pair matched the source and reconstructed Latin target in SQLite. The export, manifest, SQLite database, PDF and dataset card matched the hashes recorded for batch 1. [Input hashes and export order](inputs.json)

All 42,008 target word occurrences aligned. The review accounted for 784 internal hyphen boundaries and 76 discretionary breaks. Rows 1,330, 1,445 and 1,855 contain the discretionary breaks. Source words printed in pieces and compounds printed together are documented in the sentence notes. No alignment questions remain. [Sentence coverage](coverage.tsv) · [Discretionary breaks](soft_hyphens.tsv)

| Finding group | Clear correction occurrences | Occurrences requiring judgment |
| --- | ---: | ---: |
| Arabic-derived words and historical forms | 8 | 16 |
| Personal names, places and institutions | 14 | 24 |
| Russian titles, glosses and inflections | 10 | 15 |
| Scientific notation and identifiers | 4 | 5 |
| Word stems, compounds and suffixes | 11 | 12 |
| **Total** | **47** | **72** |

- Row 1,501 uses `функция` four times. The two Tatar phrases support the current `funksiä`. The two parenthetical Russian glosses call for `funktsiya` under the card’s Russian citation convention.
- Row 1,521 names triangle ABC. Its equal sides `АВ = ВС` currently read `AV = VS` and should read `AB = BC`.
- Row 1,855 has `статьяның → statʼyanıñ`. The card selects the stem `statya` in a documented departure from PDF §35, giving `statyanıñ`.
- Row 1,081 spells the same king’s name `Şawl` twice, then uses `Şaulnıñ` in the genitive. The three linked occurrences need a common stem decision.

The findings ledger gives each affected occurrence, its word position, both contexts, the relevant spelling authority and external evidence where used. A proposed form in a judgment entry is a candidate for discussion. [Findings](findings.tsv)

The next batch begins at export row **2,001** (`sent_002206`). Findings are queued for joint consideration after batch 5. [Checkpoint](checkpoint.json)

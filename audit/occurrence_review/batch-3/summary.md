# Batch 3 occurrence review

Export rows **2,001–3,000** run from `sent_002206` through `sent_003250`. All 1,000 sentence pairs matched their source records and reconstructed targets in SQLite. The export contains 29,551 rows. Its SHA-256 and those of the manifest, database, PDF and dataset card match the preceding checkpoint. [Inputs and export order](inputs.json)

The review covered **41,270 source word occurrences** and **41,270 target word occurrences**, including 684 internal hyphen boundaries. Hyphenated components were examined individually and counted together as one occurrence. Row 2,808 has two standalone superscript verse numbers, both retained and checked separately from words. Source and target have matching word boundaries and separators throughout. Printed splits and joins are recorded in the sentence notes. There were no added or omitted words and no unresolved alignments. [Coverage by sentence](coverage.tsv)

| Finding group | Clear correction occurrences | Occurrences requiring judgment |
| --- | ---: | ---: |
| Arabic-derived words and quoted formulas | 13 | 12 |
| Inflections, isolated suffixes and consonant softness | 16 | 1 |
| Personal and place names | 11 | 15 |
| Russian titles, quotations and institutional names | 5 | 15 |
| Russian е and omitted ё | 9 | 1 |
| Stems, compounds and printed word divisions | 10 | 1 |
| Symbols, identifiers and mixed scripts | 3 | 8 |
| **Total** | **67** | **53** |

- Row 2,079 isolates the suffix `еш` twice, once in a list and once in `күрен+еш=күренеш`. Both occurrences currently read `yış`. The correctly rendered whole word `küreneş` in the same equation establishes `eş`.
- Row 2,700 prints `го мер` and `дөнь я га` in pieces. Reading them as `гомер` and `дөньяга` identifies two corrections to the individual pieces, `go → ğo` and `yä → ya`. Both proposed forms preserve the printed spaces.
- Row 2,404 names the Turkish poet Ali Akbaş, supporting `Акбаш → Akbaş`. Row 2,981 names a village, where `Aqbaş` fits. [Turkish literature biographical dictionary](https://teis.yesevi.edu.tr//madde-detay/akbas-ali)
- Row 2,995 prints the university centre’s acronym as `VOIGES` in Latin. The university uses `VOICES`. The ledger leaves open whether to correct this source spelling in the target. [Kazan Federal University](https://kpfu.ru/vserossijskaya-olimpiada-po-tematike-evropejskogo-71058.html)

Every finding includes its row, stable ID, word position, source character offset, both contexts, and a spelling authority. External references identify names and readings where they informed the finding. Candidate spellings in judgment entries are queued for discussion after batch 5. [Occurrence findings](findings.tsv)

The next batch begins at row **3,001** (`sent_003251`). [Checkpoint](checkpoint.json)

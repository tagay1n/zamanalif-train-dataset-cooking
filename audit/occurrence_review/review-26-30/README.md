# Final review · batches 26–30

[Queue in review order](queue.tsv) · [Stable ID reconciliation](coverage-check.json) · [Full near-duplicate screen](../near-duplicates-after-30/README.md) · [Checkpoint](../checkpoint.json)

The [verified release](C01-J08-release.json) contains **28,841 pairs**. All 154 changed sentences matched the approved spans. The other 28,687 surviving records were byte-identical. The [edit ledger](C01-J08-substitutions.tsv) includes all 160 edits with original and released offsets. One edit belonged to row 921, which D2 omitted in favor of row 7,185 with the same correction. The [omission ledger](C01-J08-omissions.tsv) gives a retained ID and new row number for each of the 673 omissions. The [duplicate review](../near-duplicates-after-J08/auto-review.md) records the selection criteria.

The full scan covered all 29,514 IDs of the pre-export snapshot in order. All row references below refer to that snapshot. The historical records also include eight IDs no longer present in that snapshot. The latest five batches contain 4,522 pairs with 182,499 source word occurrences and 1,828 internal hyphens. No unresolved conversion alignment issues remain.

| Batch | Export rows | Pairs | Words | Clear | Judgment |
| --- | --- | ---: | ---: | ---: | ---: |
| [26](../batch-26/findings.tsv) | 24,993–25,992 | 1,000 | 40,343 | 8 | 10 |
| [27](../batch-27/findings.tsv) | 25,993–26,992 | 1,000 | 40,500 | 12 | 12 |
| [28](../batch-28/findings.tsv) | 26,993–27,992 | 1,000 | 40,223 | 12 | 8 |
| [29](../batch-29/findings.tsv) | 27,993–28,992 | 1,000 | 40,417 | 13 | 10 |
| [30](../batch-30/findings.tsv) | 28,993–29,514 | 522 | 21,016 | 3 | 12 |
| **Total** | | **4,522** | **182,499** | **48** | **52** |

The queue contains 100 findings in 94 sentences. [C01](C01-applied.json), [C02](C02-applied.json), [C03](C03-applied.json), [C04](C04-applied.json), [C05](C05-applied.json), [C06](C06-applied.json), [C06a](C06a-applied.json), [C06b](C06b-applied.json) and [C07](C07-applied.json) are applied in SQLite and code. Together they cover all 48 clear findings and 24 comparisons, including all 20 in the [consonant screen](C06-comparison-screen.tsv). Row 6752 now matches row 16477. Both remain in SQLite, and the export kept sent_007074 and skipped sent_016893. C07 applied seven paired changes and one Latin-only change at 27037. R02 and R06 resolved three of the 52 queued judgment calls and two J01 comparisons. [J01a](J01a-retained.json) retained boğdıxannar. [J01b](J01b-applied.json) resolved the last J01 finding and nine comparisons. [J02](J02-retained.json) retained all ten current readings. The evidence for ё is incomplete in the nine name occurrences. [J03](J03-applied.json) changed six names in five pairs and retained four. [J04](J04-applied.json) retained Qaramas-Pelʼga and repaired Жуковка → Jukovqa in 28381. [J05](J05-applied.json) changed only the patronymic initial in 25221 and retained ten other initials. [J06](J06-applied.json) repaired eight pairs including the two additional ҮО occurrences in 23 and 4733. [J07](J07-applied.json) repaired nine occurrences in eight pairs, including words 14 and 31 of row 6579. [J08](J08-applied.json) restored бирергә in 26506. Rows 27474, 29112 and 29198 remain eligible with their printed noise intact.

All 100 queued decisions are complete. The review changed 69 queued spans and 91 comparison spans in 155 pairs, retaining 31 queued and 27 comparison occurrences. The [original screen](../near-duplicates-after-30/README.md) predates the approved changes. A new scan of the installed export reproduced exactly the [380 retained comparisons](../near-duplicates-after-J08/auto-retained.tsv). The original 48 clear proposals comprise 32 target changes, eight source-only repairs and eight paired repairs. The 52 judgment calls cover 35 readings and 17 source questions. A multiword span counts as one finding. The queue points to the one-based TSV record number including the header, so embedded newlines do not affect lookup. Each original record contains both contexts, stable ID, word position, reasoning and references.

## Review order

| Group | Focus | Findings |
| --- | --- | ---: |
| C01 | Clipped endings and broken words | 6 |
| C02 | Names, places and a surname dative | 5 |
| C03 | Russian titles and glosses, Chuvash title and Russian softness | 6 |
| C04 | Labels, initials and abbreviations | 9 |
| C05 | Stems, place-name lookalikes and the аеру family | 6 |
| C06 | Source-only repairs for anomalous consonants paired with k | 8 |
| C07 | Paired repairs to boundaries and letters | 8 |
| J01 | Russian citation or Tatar use, loan stems | 5 |
| J02 | Possible ё in names and an adjective | 10 |
| J03 | Personal names and related stems | 7 |
| J04 | Place names and case endings | 2 |
| J05 | Initials with incomplete evidence | 11 |
| J06 | Source initials and letter substitutions | 6 |
| J07 | Source words with a possible competing reading | 7 |
| J08 | Broken words, mixed passages, keyboard and URL boundaries | 4 |

## Russian endings across the dataset

The six Russian ending groups are resolved. The [original J01 follow-up](J01-remaining.tsv) predates the hard-sign review. [R01](R01-applied.json) applied Rossiya to twelve quoted names, including all six farms and artels. The [original proposal](R01-proposals.tsv) predates the farm decision. [R02](R02-applied.json) changed the record label to Melodiya and retained four readings from J01. [R03](R03-applied.json) changed 13 quoted names in 11 sentences, including Prompartiya in 5213. The two unquoted uses in 13159 and 23680 keep prompartiä. [R04](R04-applied.json) changed eleven quoted names, including Татмелиорация and Гармония. [R05](R05-applied.json) changed ten occurrences including Elegiya, Sardariya and Poloniya. Rapsodiä and both uses of Yevropa-Aziä stay compact. [R06](R06-applied.json) changed seven occurrences and retained eighteen, resolving the J01 overlap at 25768 and matching the ensemble name at 5303 with 7410. The [candidate list](russian-endings-screen.tsv) records the review decisions.

## Separating hard signs

The [screen](J01b-screen.json) found 2,940 matches in 2,142 export rows. [J01b](J01b-applied.json) removed the apostrophe from all eight marked ъю occurrences in seven dictionary entries. The spelling is now konyunktur in 9804 and konyunktura in 29093. Both of the previously unmarked ъю occurrences and all three [control tokens](J01b-proposals.tsv) retained their spellings. The loanword rule now gives yu after separating ъ.

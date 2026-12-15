# Batch 21 · first of five before review

Complete on the [recorded inputs](inputs.json). The first pair follows sent_020439, now at row 19,993 after the exclusion of sent_018695. The export has 29,515 pairs. The [approved Baltic changes](../repeat-16-20/Baltic-applied.json) explain the live SQLite hash and affect no pair here.

| Measure | Result |
| --- | ---: |
| Rows in physical JSONL order | 19,994–20,993 |
| Stable IDs at the two ends | sent_020440 – sent_021443 |
| Pairs reviewed and matched to SQLite | 1,000 |
| Word occurrences on each side | 40,421 |
| Internal hyphen boundaries | 468 |
| Unresolved alignment questions | 0 |
| Clear correction occurrences | 10 in 10 pairs |
| Spelling or interpretation questions | 12 in 10 pairs |
| Source or layout questions | 91 in 62 pairs |
| All judgment cases | 103 in 71 pairs |
| All findings | 113 in 81 pairs |
| Comparison occurrences outside the batch | 16, excluded from all counts above |

Row 20,457 has both an initial and a source question. The counts by type overlap there. No corrections were applied. Hold decisions until batch 25.

## Records and checks

- [Coverage](coverage.tsv) gives one row per sentence in order. The short note identifies a point checked in that pair. For each complete pair the review followed source and output in sequence, including repeats, quoted passages, names and every hyphen component.
- [Findings](findings.tsv) gives the source and output in context, proposed reading or verification needed, rule and supporting evidence. Rows and word numbers start at one. Character offsets start at zero and count Unicode code points in the decoded fields. Two multiword findings use an anchor and a full span. Each affected position appears in coverage.
- [Comparisons](comparisons.tsv) records individual follow-ups elsewhere in this export. Consult the corresponding batch finding for the rule and any evidence. They confer no additional sentence coverage.
- [Mechanical checks](preflight.json) include SQLite matching and separator alignment. For counting, letter sequences include initials, abbreviations, Latin fragments, Roman numerals and alphabetic suffixes next to digits. Numbers themselves and punctuation are excluded. Internal hyphens and apostrophes stay inside the word. Arabic combining marks remain attached. Every source word aligned to one target word with the same outer separators. There were no conversion-side additions, omissions, splits or joins. The printed split in культура, ларны (20,118) and the three pieces of поли с ы (20,653) are preserved in both fields. Proposed boundary repairs are separate from alignment.
- The second check compared whole words, components, inflections and stem variants across the export. An independent letter-pattern pass and targeted checks of initials, vowels, glides, suffixes and ц supplied candidates for contextual rechecking. The [PDF](../../../docs/Latin%20grafikası%20nigezendä%20tatar%20alfavitın%20torğızu%20turında.pdf) governs except for [documented spelling choices](../../../DATASET_CARD.md). Evidence about identity or pronunciation is separate from the rule for spelling.

## Clear proposals held for review

| Type | Export rows | Proposed change |
| --- | --- | --- |
| Names and abbreviations | 20,011 · 20,845 · 20,146 | Initial Ğ → G for Гәрәй Рәхим and Гульнур Халиуллина. Ем. Ярославский takes Yem. |
| Mixed letters | 20,045 · 20,605 · 20,718 | kürsätkeçläp → kürsätkeçlär and both qaray → qaraw. The intended readings are recoverable with the source preserved. |
| Russian gloss | 20,164 | ravnovesie → ravnovesiye |
| Cropped name | 20,458 | Restore Николай → Nikolay on both sides from the intact second reference to the same ruler. |
| Surname vowels and glides | 20,810 · 20,987 | Tyunev → Tyunyov and Bodryaeva → Bodryayeva |

## Context that matters for the next review

- The [bibliography for Ләбиб Лерон](https://tatarile.tatar/files/pdf/bbfe4c3fe13cb8d0afc70f92102b4d85.pdf#page=167) identifies the article in 20,011. The initial comes from Гәрәй as at 168. At 19,897 the literary historian is [Гали Рәхим](https://tatarica.org/tat/razdely/kultura/literatura/shheslr/rhim-gali). Avoid changing every Г. Рәхим together.
- The [ministry list](https://mon.tatarstan.ru/file/pub/pub_45101.pdf#page=18) identifies the accountant at 20,845. Other resolved initials include Q in 20,277 from [Кадрия](https://kpfu.ru/Kadria.Fatxullova), Ğ in 20,584 from [Гыймаделислам](https://tatarica.org/tat/razdely/istoriya/novejshee-vremya/personalii/galiev-rinat-gyjmadelislam-uly), Q in 20,858 from [Каюмович](https://www.rusprofile.ru/id/3717970) and Ğ in 20,868 from [Габбасович](https://declarator.org/office/7002?active-tab=document-56264). Leave unresolved initials provisional.
- The [district biography](https://spas-rt.ru/catalog/document/tiunev-sergei-ivanovic) confirms Тюнёв in 20,810. The contradictory evidence about Мельников-Печерский in 20,135 remains open. See the two sources in the findings.
- At 20,528 one French representative supports the Tatar possessive upolnomoçennıyı. At 20,738 the isolated instrumental opisaniem follows the earlier [mixed wording decision](../review-1-5/judgment.md#retained-spellings-3). The Russian book title at 3,727 gives opisaniyem. At 20,918 moto and sikl explain motosiklda, consistent with 8,334 and 18,974.
- The newspaper names at 20,820 and 28,694 both use Yalaw. The [Chuvash entry](https://en.wiktionary.org/wiki/ялав#Chuvash) and [sound guide](https://en.chuvash.org/wiki/Chuvash%20speech%20sounds%20and%20how%20to%20write%20them%21) support the w-like final sound. The Turkmen resort in 20,909 is attested as [Awaza](https://www.turkmenistan.gov.tm/tk/habar/113100/awaza-milli-syyahatcylyk-zolagynda-amul-hazar-atly-yorisi-dabaraly-yagdayda-jemlendi).
- At 20,125 the guide’s §39(b) häläk and the preserved source vowel in hälaq leave a narrower consonant question. The Academy entries for һәлак and һәлакәт support separate readings. The disaster noun consistently gives hälakät at 20,415, 20,704 and 20,924. At 20,681 the printed и of Балтик distinguishes Baltik from Балтык and Балтыйк.
- Source questions include repeated losses of distinguishing marks, competing stems in parallel clauses, clipped fragments and damaged word boundaries. A faithful conversion of noisy text can stay. Only consider paired repairs where the training risk justifies them. See the [card’s source policy](../../../DATASET_CARD.md#script-confusion-and-source-repairs).

[Checkpoint](checkpoint.json) · Next batch starts at 20,994, sent_021444. 8,522 pairs remain in this export. Repeat the [near-duplicate check](../near-duplicates-after-15/README.md) after the full scan.

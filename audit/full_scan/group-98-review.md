# Final consolidated review · Group 98

Group 98 is complete in `c205c46`. The last nine SQLite reviews produced the ten approved spelling changes in eight sentences. All 29,551 export records, the manifest and all 92 locations in the final spelling discussion were verified. The suite ran 558 tests with four skips. The card now lists the ten approved bases inferred from suffixed forms and the attested КМР → QMR. The backup is in `data/audit-backups/before-group-98-final-families/`. The final abbreviation entries were approved and applied to the dataset card in `154803c`. [Final abbreviation decisions](final-card-discussion.md)

## Earlier review record

The remaining approved Group 98 readings were applied in `4129ad5` and `903f8a0`. Across 29,551 export records, exactly 106 tokens in 98 sentences changed. These comprise 92 high-confidence occurrences, five гамь readings, both approved abbreviations and seven Tatar place-name occurrences. All 143 decision and comparison locations were verified. Two Tatar addresses give Багряж авылы → Bağryaj awılı. Three comparisons in a Russian heading, address and quoted school name retain g. The card adds 305 bare pairs verified against the export. Ten bases inferred from suffixed forms and КМР remain for discussion. [Applied locations and keeps](group-98-final-approved.tsv) · [Next discussion](group-98-last.md) · [Inventory status](group-98-inventory-disposition.tsv)

The approved portion of Group 98 was applied in `f2effc6`. Thirty SQLite reviews reproduce 62 token changes in 52 of 29,551 export records. All 25 дуга forms now use the stem dug-, all four ТТГК occurrences use TTĞQ through inflection, and the joined гомумевропа gives ğomumyevropa. The staged and live exports matched byte for byte, the manifest matched the baseline, and 78 export tests passed. [Applied occurrences](group-98-approved-discussion.tsv) · [Next discussion](group-98-next.md) · [92 outstanding high-confidence occurrences](group-98-outstanding-high.tsv)

## Original proposal and evidence

See the [confidence review](group-98-confidence.md) for the revised recommendations on дуга, ТТГК and the cases that need discussion.

Group 97 was committed in `d974a00` and is in the SQLite database and released export. The original proposal covered the 154 token corrections below, the suffix-free card inventory, and the recommendation to keep the other recorded comparisons. The baseline for applying this group is the Group 97 export of 29,551 sentences.

| What changes | Tokens | Evidence and example |
|---|---:|---|
| Tatar stems and suffixes | 79 | The corpus spells out the pronunciation in `юнь (йүн)`, supporting `юнь → yün`. The basic form `гомум → ğomum` explains the initial consonant in `гомумроссия → ğomumrossiä`. |
| Consonants in loans | 33 | The 114 examples of `начальнигы → naçalʼnigı` support `начальнигын → naçalʼnigın`. The pilot in `летчигын → lyotçigın` also takes the omitted-ё reading established in Group 44. |
| Names and compounds | 23 | The passages about Baku have `Бакуда → Bakuda`, supporting `Бакудагы → Bakudağı`. For `Покров-Урустамак`, the proposal carries the final q of the existing `Покровский-Урустамак` reading across the two references to the Bauly settlement. [Tatarica on the settlement](https://tatarica.org/tat/razdely/municipalnye-obrazovaniya/municipalnye-rajony/bauly-rajony/pokrovskij-urustamak) |
| Initialisms | 14 | `Казан дәүләт педагогика институты` is spelled out in sent_020541, giving `КДПИ → QDPİ`. In sent_001148 the rector’s name identifies `Казан дәүләт энергетика университеты`, giving `КДЭУ → QDEU`. The district abbreviations written `ЮМР` take a single initial Y under the card’s Tatar rule. [Tatar-inform on the energy university](https://tatar-inform.tatar/news/yaz-guzale-2026-bu-maturlyk-baigese-gena-tugel-telebezne-millatebezne-kursatu-da-5921868) |
| Soft signs | 5 | The forms `альбомның → alʼbomnıñ` and `ансамбльдә → ansamblʼdä` carry the reviewed stem through the Tatar ending. |

The [73 spelling pairs](group-98-by-form.tsv) give every current and proposed spelling and its reason. The [154 exact locations](group-98-final.tsv) identify the source offset, complete current and proposed training token, context and database review authority.

**ТТГК depends on its expansion.** In sent_001284 the author writes *татар телен гамәлгә кую*. Both bare mentions would take `TTĞQ`, matching the same sentence’s `ТТГКның → TTĞQnıñ`. The 1925 quotation in sent_019215 leaves the last word unstated. I recommend changing only G to Ğ there, giving `TTĞK`. The alternative expansion with *кертү* is attested for the commission. The quotation itself does not establish which expansion its speaker used. [Tatarica’s entry with кертү](https://tatarica.org/tat/razdely/istoriya/novejshee-vremya/komissiya-po-realizacii-tatarskogo-yazyka) · [Historical wording with кую in Казан утлары](https://kazanutlary.ru/j-archive/journal-materials/1982-12/sovet-chorynda-dbi-telebezne-seshe)

**Dataset card.** The [proposed appendix additions](group-98-card-bases.tsv) list 319 pairs covering 318 distinct Cyrillic or source-script bases. The appendix records observed usage, with the approved Group 98 forms taking effect together. Each pair has a source occurrence. Some forms are attested only with an attached ending. The entries include `МТС → MTS`, `ЮИМ → YİM` and `УУГ → UUĞ`. The list includes units and conventional short forms already within the card’s scope. It records abbreviated spellings without assigning unverified expansions. Capitalized headings, ordinary words, initials and unidentified strings remain in the diagnostic inventory.

**Recommended keeps.** In sent_005091, `һәрбер объективка яки окулярга` pairs two datives and gives `obyektivqa`. In sent_023051, the document name `белешмә-объективка` gives `obyektivka`. The same distinction explains procurement `лотка → lotqa` beside plural `лоткалар → lotkalar`. The compact `ie` in Tatar use of `учреждение` follows Group 96. Russian titles such as `Большая Советская Энциклопедия` retain their quoted reading. For `Баграж`, even the same locality has competing spellings of г, and the available place-name evidence identifies the locality without settling the Latin consonant. I recommend keeping those readings in this release. The [same-form register](group-98-same-form.tsv) gives live counts and sample passages for all 156 source forms with multiple readings.

## Reconciliation and resumption

| Original primary findings | Rows |
|---|---:|
| Current reading matches the original proposal | 5,248 |
| Original agreement or hypothesis-control row | 3,045 |
| Earlier group record at the same location | 689 |
| Group 2 combined boundary decision | 37 |
| Total | 9,019 |

The [reconciliation](group-98-reconciliation.tsv.gz) records those 9,019 findings and 71,488 comparison locations against the current export. No explicitly deferred occurrence from Groups 1–97 remains open. Of the 154 final proposals, 33 occur at original comparison locations. The others come from related-form and secondary checks. The release-wide scan indexed 1,217,072 occurrences. Automated screens have broader coverage than individual contextual review. A recommendation to keep a comparison means the available evidence did not justify a further correction.

The [coverage index](group-98-coverage.tsv) accounts for each original scan table. The [supplementary locations](group-98-supplement.tsv.gz), [secondary comparisons by original row](group-98-secondary-forms.tsv.gz), and [comparison counts by live form](group-98-comparison-by-form.tsv) retain the underlying evidence. Historical group references at an offset can concern a different feature of the same word.

After approval, use the full-token register against SQLite and the appendix register against the card. Verify that only the 154 listed tokens in 137 records change, and check the export manifest. The Group 97 baseline JSONL SHA-256 is `18144b7bac151664387a79c9b0c64e7b82bcafbf6b605b853c3ebbaef72333c6`.

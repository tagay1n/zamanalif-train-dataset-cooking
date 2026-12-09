# Group 98 confidence review

Group 98 is complete in `c205c46`. The last nine SQLite reviews produced the ten approved spelling changes in eight sentences. All 29,551 export records, the manifest and all 92 locations in the final spelling discussion were verified. The suite ran 558 tests with four skips. The card now lists the ten approved bases inferred from suffixed forms and the attested КМР → QMR. The backup is in `data/audit-backups/before-group-98-final-families/`. The final abbreviation entries were approved and applied to the dataset card in `154803c`. [Final abbreviation decisions](final-card-discussion.md)

## Earlier review record

The remaining approved Group 98 readings were applied in `4129ad5` and `903f8a0`. Across 29,551 export records, exactly 106 tokens in 98 sentences changed. These comprise 92 high-confidence occurrences, five гамь readings, both approved abbreviations and seven Tatar place-name occurrences. All 143 decision and comparison locations were verified. Two Tatar addresses give Багряж авылы → Bağryaj awılı. Three comparisons in a Russian heading, address and quoted school name retain g. The card adds 305 bare pairs verified against the export. Ten bases inferred from suffixed forms and КМР remain for discussion. [Applied locations and keeps](group-98-final-approved.tsv) · [Next discussion](group-98-last.md) · [Inventory status](group-98-inventory-disposition.tsv)

The approved portion of Group 98 was applied in `f2effc6`. Thirty SQLite reviews reproduce 62 token changes in 52 of 29,551 export records. All 25 дуга forms now use the stem dug-, all four ТТГК occurrences use TTĞQ through inflection, and the joined гомумевропа gives ğomumyevropa. The staged and live exports matched byte for byte, the manifest matched the baseline, and 78 export tests passed. [Applied occurrences](group-98-approved-discussion.tsv) · [Next discussion](group-98-next.md) · [92 outstanding high-confidence occurrences](group-98-outstanding-high.tsv)

## Original proposal and evidence

Discussion checkpoint. The original approval registers preserve the earlier proposals. The assessment below supersedes the blanket approval recommendation. This assessment preceded the decisions recorded above.

| Assessment of the original 154 token changes | Occurrences |
|---|---:|
| High confidence as proposed | 94 |
| Medium confidence as proposed | 53 |
| Withdraw the proposed g in the дуга family | 6 |
| Replace one proposed TTĞK with TTĞQ | 1 |

**Дуга.** The stored Academy English–Tatar dictionary entry ARC (alignment 471, Latin entry 289076) explicitly gives *duğa* for a mathematical arc and *elektr duğası* for an electric arc. In sent_005375 the same horse harness has both дуганы → duğanı and дуга → duga. Recommend keeping all six occurrences with ğ and aligning the other 19 occurrences in this family to duğ-. Those 19 are an additional proposal for discussion outside the original 154. [Academy dictionary entry](https://suzlek.antat.ru/text.php?id=289076&sourname=30&kind=1)

**ТТГК.** The SQLite samples for sent_001284 and sent_019215 share source_id f29841439a30cda722d979a079ce49ba. The monograph explicitly defines its abbreviation as татар телен гамәлгә кую. It uses the abbreviation again in the 1925 quotation. Recommend TTĞQ for all three bare mentions, keeping the already correct TTĞQnıñ and listing only the TTĞQ base for these passages. This revises the recommendation for one token and removes one planned card row.

| Medium-confidence family | Tokens | Recommendation and evidence |
|---|---:|---|
| игтибар and its inflections | 27 | Prefer iğtibar-. The book uses iğtibarlı and the corpus has игтибарлыкларын → iğtibarlıqların with the same omitted ъ. Extending that reading to the shorter printed forms is a dataset decision. |
| мәгьнә and its inflections | 4 | Prefer mäğnä-. The passages mean “meaning” and the reference uses mäğnäle. The source spells гь where the standard word has гъ. |
| Урустамак | 7 | Prefer Urustamaq. The parallel Покровский-Урустамак has q and the settlement is identifiable. The Cyrillic gazetteer does not independently establish a Latin spelling. |
| Европа in compounds | 4 | Prefer yevropa in the three hyphenated һинд-европа occurrences. The single joined гомумевропа has weaker evidence for a glide after м. Recommend retaining ğomumevropa there unless the component boundary is intended to preserve the glide. |
| ЮМР and ЮМРның | 8 | Prefer YMR and YMRnıñ under the card’s Tatar initials rule. The Ютазы passages supply the district name, including in the same source document as sent_007635. The Югары Ослан passage has three printed initials and no О. The language and treatment of the abbreviation require interpretation. |
| туваларда and тувалылар | 2 | Lean toward v on the evidence of Тува and Туваның. These tokens name the people. The established place-name spelling alone does not settle the ethnonym. |
| синодигына | 1 | Lean toward sinodigına. This is the church’s commemoration book. The voiced loan stem agrees with comparable -ик nouns; the corpus supplies no second occurrence of this form. |

The paper gives fin-uğır explicitly in §44(4), supporting all three фин-угырлар changes. Other high-confidence examples include юнь (йүн) in sent_005948 and the full name Казан дәүләт педагогика институты in sent_020541.

The appendix proposed 319 rows. Removing TTĞK leaves 318. Ten of the original sample forms display their bases with endings attached, including ДМСда and КДАТУның. An attested spelling is evidence of how the release represents a base. Some records do not supply a definitive expansion. Treat those rows as descriptive inventory entries. [Original card register](group-98-card-bases.tsv)

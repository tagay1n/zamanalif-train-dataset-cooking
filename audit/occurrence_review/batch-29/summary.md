# Batch 29 · fourth of five before review

Reviewed **27,993–28,992**, from `sent_028472` to `sent_029477`. The [input hashes and ordering](inputs.json) match batch 28. All 1,000 pairs match the [SQLite check](preflight.json) under the manifest policy. All proposals remain pending.

| Measure | Count |
| --- | ---: |
| Completed pairs | 1,000 |
| Source words checked | 40,417 |
| Target words checked | 40,417 |
| Internal hyphen boundaries | 382 |
| Splits, joins, omissions or additions introduced during conversion | 0 |
| Clear corrections | 13 in 13 sentences |
| Judgment calls | 10 in 8 sentences |
| Unresolved alignment questions | 0 |

[Coverage](coverage.tsv) follows the one-based export order. Each hyphenated word counts once. Its components were checked separately. Digits and punctuation were compared in the gaps between words. The paired text preserves the source boundaries, including the printed join in итүчеадминистратив at 28,935, the two spellings of 1 күбрәк in 28,793 and the space after мәгълүмати- at 28,992. These are source features. The audit found no missing or extra words on the Latin side.

## Findings pending review

[All 23 occurrences](findings.tsv) have a stable ID, word number, offsets, context from both sides, a proposed disposition and the supporting rule. The 21 affected sentences include three uncertain initials in 28,443.

| Group | Occurrences | Scope |
| --- | ---: | --- |
| Names and initials | 3 | Куккуз in Апас, the patronymic initial in А.Г.Нуриев, and ГТТӨҖ |
| Lookalikes with a recoverable reading | 6 | aepyча, Ε, ACO-4, ΤΡ, Tay, Hурлат. Keep the printed source and correct the target. |
| Source consonants | 3 | The anomalous ҡ or қ in ҡирәкле, оппортунистиқ and қөннәре is paired with k. Retain the current targets and repair the source to avoid teaching the wrong consonant. |
| Both scripts | 1 | The uppercase Ə in хезмәткƏ reached the Latin ending unchanged. Restore lowercase ә and ä. |
| Unconfirmed readings | 9 | Four initials, two surnames with possible omitted ё, Жуковкага, Спасение and богдыханнар |
| Source question | 1 | Ёомай has a literal target. The [book](https://www.antat.ru/tt/iyli/publishing/book/%D0%A5%D0%B0%D0%B7%D0%B8%D0%B5%D0%B2%D0%B0-2018.pdf#page=183) repeatedly gives Һомай after this list, while the [parallel article](https://ft.antat.ru/uploads/114055c62d4a022c77-Hazieva-Demirbashcom-16-23.pdf#page=3) gives Умай. |

## Consistency checks

The comparison index included all 29,514 pairs. It grouped whole words and hyphen components, folding case with separate dotted and dotless Latin i. Of 10,984 keys in the batch, [61 had multiple readings](variants.tsv) in the export. Related stems and endings were checked separately, including changes in к, г and в. [Comparison records](comparisons.tsv) give 100 examples from 88 other rows. They add no coverage.

- **Initials.** The [committee roster](https://okn.tatarstan.ru/file/pub/pub_1728710.pdf#page=6) supports Геннадьевич in 28,325, and the [Congress programme](https://tatar-congress.org/turynda/btk/gomumtatar-tobek-tarihyn-oyrenycheler-zhemgyyate/) supplies Гомумтатар in 28,645. The expansions determine the stem, and §§15–16 distinguish G and Ğ. At 28,577 the [biographical entry](https://tatarica.org/ru/razdely/obrazovanie/personalii/muhutdinov-nasyh-kamalovich) supports retaining Q for Камалович.
- **Same print, different functions.** Комсомолец denotes a member at 27,999 and forms part of the newspaper title at 28,505. Compare the plural at 28,902. The two instances of КФУ in 28,868 concern a service centre, as КФҮтә confirms. Keep KFU under the card. Диван at 28,546 names a literary work, while диванга at 3,561 refers to furniture (§§30–31).
- **Local language.** The teaching term аудирование modifies күнегүләрен in 28,646 as in 24,533. Its Tatar explanation is parenthetical. At 28,690 вырубку, кронирование is a Russian list ending before яки, as in 13,477. The insurer in 28,491 also appears in 14,494. Review both with the one-word name question in batch 28.
- **Source noise.** The Latin text mirrors сет at 28,261 and кечен at 28,779. Neither row has the direct within-sentence competition that prompted questions at 26,511 and 25,553. Clippings, repeated letters and spacing remain as printed where the conversion is transparent.

[Resume](checkpoint.json) at **28,993 · sent_029478** after rechecking the hashes. Batch 30 comprises the final 522 rows. After that batch, review batches 26–30 together and repeat the [near-duplicate screen](../near-duplicates-after-15/README.md).

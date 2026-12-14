# Review order for batches 6–10

The [five ledgers](../batches-6-10.md) cover rows 5,000–9,999 on the [batch 10 baseline](../batch-10/inputs.json). The 575 findings appear once each below in 44 groups. Group numbers are local to batches 6–10.

| Review stage | Groups | Occurrences |
|---|---:|---:|
| [High-confidence corrections](clear.md) | C01–C18 | 263 |
| [Spelling and interpretation](judgment.md) | J01–J18 | 202 |
| [Source and layout questions](source-review.md) | S01–S08 | 110 |

**Review complete.** The [decision ledger](decisions.tsv) accounts for all 575 findings across 44 groups. Reviewers corrected 492, retained 81 and resolved two by excluding a damaged pair. No findings remain open.

After the C01–C18 release, J01–J18 and S01–S08 applied [474 approved edits](J01-S08-substitutions.tsv) in 355 pairs, including 245 supplemental edits. Of these edits, 452 changed the target and 197 changed the source, including 22 source-only repairs. An [already omitted SQLite duplicate](J18-duplicate-applied.json) received the same Y-zıyan reading as its retained counterpart.

The [verified release](J01-S08-release.json) contains 29,546 pairs. Compared with the C01–C18 release, 354 retained pairs changed exactly as approved and 29,192 are byte-identical. One pair was excluded and three later IDs became exact duplicates, including one edited pair. Of the 5,000 pairs reviewed in this block, 4,998 remain. Resume at `sent_010362` in row 9,998.

**Earlier C01–C18 release.** [C01](C01-applied.json), [C02](C02-applied.json), [C03](C03-applied.json), [C04](C04-applied.json), [C05](C05-applied.json), [C06](C06-applied.json), [C07](C07-applied.json), [C08](C08-applied.json), [C09](C09-applied.json), [C10](C10-applied.json), [C11 part 1](C11-part1-applied.json), [C11 part 2](C11-part2-applied.json), [C12](C12-applied.json), [C13](C13-applied.json), [C14](C14-applied.json), [C15](C15-applied.json), [C16](C16-applied.json), [C17](C17-applied.json) and [C18](C18-applied.json) applied 263 ledger corrections and 300 supplemental occurrences in SQLite and conversion code across 501 pairs. These include 17 source repairs. The [verified release](C01-C18-release.json) contains exactly these [563 Latin changes and 17 paired source repairs](C01-C18-substitutions.tsv). The other 29,049 pairs and the manifest are byte-identical to the batch 10 baseline. All high-confidence proposals are resolved. Supplemental checks do not advance sentence coverage.

The first stage affects 225 pairs. The other two stages together affect 265 pairs. Fourteen pairs occur in both sets. C18 includes S01 row 5,699, counted once. In J09, only word 4 at row 9,764 changed. Word 18 was retained.

Follow each row and word link for source and target context, authority and any external evidence. The word position is one-based. Some source questions use the nearest word to locate an adjacent symbol or number. Refer to the batch's numeric spans where provided. A decision is specific to the listed occurrences unless an extension is expressly agreed.

[Checkpoint](../checkpoint.json) · [Previous review](../review-1-5/README.md)

## High-confidence corrections

| Group | Decision | Occurrences |
|---|---|---:|
| [C01](clear.md#c01) | Dative -qa on names and a term for a person | 5 |
| [C02](clear.md#c02) | Comparatives, verb endings and consonant reduction | 11 |
| [C03](clear.md#c03) | Detached endings and the genitive of власть | 14 |
| [C04](clear.md#c04) | Young people and years in compounds | 12 |
| [C05](clear.md#c05) | Vowels in stems, possessives and dates | 14 |
| [C06](clear.md#c06) | Loan stems, printed variants and ц before a suffix | 15 |
| [C07](clear.md#c07) | Learned stems and prayers with ğ | 15 |
| [C08](clear.md#c08) | Hamza and consonant softness | 12 |
| [C09](clear.md#c09) | Russian -ия in titles, names and glosses | 20 |
| [C10](clear.md#c10) | Russian plural adjectives and participles in -ие | 21 |
| [C11](clear.md#c11) | Russian nouns in -ие, pronouns and other Russian forms | 17 |
| [C12](clear.md#c12) | Historical regions, settlements and countries | 18 |
| [C13](clear.md#c13) | Tatar names and surnames with ğ, q, k or w | 14 |
| [C14](clear.md#c14) | Other names, initial glides and vowel sequences | 13 |
| [C15](clear.md#c15) | Identified readings of omitted ё | 15 |
| [C16](clear.md#c16) | Units, formulas, scientific labels and list letters | 16 |
| [C17](clear.md#c17) | Personal initials, abbreviations and mixed scripts | 18 |
| [C18](clear.md#c18) | Source text, numbers and mistaken letters | 13 |

## Spelling and interpretation

| Group | Decision | Occurrences |
|---|---|---:|
| [J01](judgment.md#j01) | The same name in different contexts | 12 |
| [J02](judgment.md#j02) | Places, peoples and regional names | 11 |
| [J03](judgment.md#j03) | Names from other Turkic languages and international names | 14 |
| [J04](judgment.md#j04) | Given names, historical figures and religious names | 8 |
| [J05](judgment.md#j05) | Family names and patronymics | 11 |
| [J06](judgment.md#j06) | Possible ё in recurring names and foreign forms | 11 |
| [J07](judgment.md#j07) | Possible ё after ч or ш | 11 |
| [J08](judgment.md#j08) | Other personal names with uncertain ё | 12 |
| [J09](judgment.md#j09) | Possible ё in places and common nouns | 6 |
| [J10](judgment.md#j10) | Russian wording within Tatar passages | 8 |
| [J11](judgment.md#j11) | Datives, clusters, compounds and loan consonants | 13 |
| [J12](judgment.md#j12) | Consonants of learned stems and historical forms | 14 |
| [J13](judgment.md#j13) | Consonants in variant or damaged spellings | 14 |
| [J14](judgment.md#j14) | Glides, diphthongs and personal names | 13 |
| [J15](judgment.md#j15) | Remaining vowels and boundaries | 14 |
| [J16](judgment.md#j16) | Hamza and soft signs | 10 |
| [J17](judgment.md#j17) | Initials and personal references | 12 |
| [J18](judgment.md#j18) | Acronyms, scientific labels and units | 8 |

## Source and layout questions

| Group | Decision | Occurrences |
|---|---|---:|
| [S01](source-review.md#s01) | Letters in place of digits, page references and identifiers | 14 |
| [S02](source-review.md#s02) | Formula notation, isolated symbols and damaged punctuation | 14 |
| [S03](source-review.md#s03) | Mixed alphabets and lookalike characters | 13 |
| [S04](source-review.md#s04) | Identities, initials and place names | 15 |
| [S05](source-review.md#s05) | Missing spaces in administrative and descriptive phrases | 16 |
| [S06](source-review.md#s06) | Hyphens, broken words and other lost boundaries | 16 |
| [S07](source-review.md#s07) | Possible misreadings in ordinary words and repeated expressions | 14 |
| [S08](source-review.md#s08) | Other source readings and missing letters | 8 |

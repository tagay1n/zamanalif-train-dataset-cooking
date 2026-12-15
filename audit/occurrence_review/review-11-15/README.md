# Review order for batches 11–15

**All decisions for batches 11–15 are complete.** The [verified release](OCR-S-final-release.json) contains 29,516 pairs. The [change log](OCR-S-final-substitutions.tsv) lists all 1,199 approved edits by ID and baseline offset, including the [last four Latin corrections](S-final-applied.json). Among the retained IDs, 722 pairs changed in both scripts, 88 only in Zamanalif and nine only in Cyrillic. All other 28,697 retained lines match their C15 bytes exactly.

The [duplicate ledger](OCR-S-final-duplicates.tsv) maps each of the 30 newly omitted IDs to its retained pair. Four omitted IDs had edits. For those rows the substitution log gives the final offsets before deduplication and the surviving ID. Historical row numbers below refer to the 29,546-pair baseline.

| Row | Sample | Printed Cyrillic | Before | Approved |
|---:|---|---|---|---|
| 13,059 | sent_013454 | Заклга | Zaklga | Zaklğa |
| 13,857 | sent_014256 | мәглүмреченнән | mäglümreçennän | mäğlümreçennän |
| 15,173 | sent_015577 | мәглүм | mäglüm | mäğlüm |
| 25,799 | sent_026246 | мәглүм | mäglüm | mäğlüm |

At 13,059 the construction before кадәр and the later 5 елга кадәр support the [dative ending](../../../DATASET_CARD.md#L411) -ğa. The damaged base remains uncertain. At 13,857 the join is preserved. The three мәглүм forms follow [C03](clear.md#c03) and [the card](../../../DATASET_CARD.md#L1058) for the consonant in the same stem without ъ. Rows 15,173 and 25,799 are comparison edits outside the five batches and add no sentence coverage.

## When to leave OCR artifacts in place

Keep the printed text if the target accounts for it in context. A typo, unexpected name, clipped word, repetition or unusual space alone is insufficient reason for repair. Consider a correction when the damage could teach a misleading letter, stem or boundary mapping. Flag ambiguous readings before changing a pair. This judgment concerns the training examples. No model evaluation was run.

The [retention review](S-retention.tsv) checked 228 spans in 194 SQLite pairs against the baseline and recorded substitutions. It retained 226 spans without edits. For example, яшләр → yäşlär already preserves the reading and булганд → bulğand ends in the same place on both sides. The [two questions](S-conversion-review.tsv) left by that pass were subsequently resolved above. Earlier repairs stand.

## Review history

[J01](J01-applied.json) resolved 13 occurrences and added five related edits. [J02](J02-applied.json) changed nine occurrences and retained five. [J03](J03-applied.json) changed five readings and retained seven. [J04](J04-applied.json) changed seven readings and three related occurrences and retained three. [J05](J05-applied.json) changed two readings and retained five. [J06](J06-applied.json) changed two Latin readings and one pair and retained eight. [J07](J07-applied.json) changed five readings and seven related occurrences and retained four. [J08](J08-applied.json) changed three readings and retained eight. [J09](J09-applied.json) changed seven listed occurrences and sixteen related ones and retained five. [J10](J10-applied.json) changed two listed occurrences and sixteen related ones and retained six. [J11](J11-applied.json) retained all 12 readings and resolved the S28 initial at row 10,529, word 17. [J12](J12-applied.json) changed seven Latin readings and three source forms across eight pairs, including two related occurrences. Two pairs stayed unchanged. [J13](J13-applied.json) changed seven Latin readings in five pairs, including three related occurrences, and retained five readings. [J14](J14-applied.json) repaired both fields in five occurrences and only Cyrillic in six. All 147 spelling questions are resolved. [S01](S01-applied.json) resolved ten listed questions and one from S04. S02 was already complete. [S03](S03-applied.json) resolved three questions, added four related corrections and retained one comparison. The [high-confidence pass](S-auto-applied.json) resolved 116 more questions. The [queue after that pass](S-auto-remaining.tsv) had 228 questions in 37 groups. The [five ledgers](../batches-11-15.md) contain 1,681 occurrences across 1,079 pairs. [C01](C01-applied.json), [C02](C02-applied.json), [C03](C03-applied.json), [C04](C04-applied.json), [C05](C05-applied.json), [C06](C06-applied.json), [C07](C07-applied.json), [C08](C08-applied.json), [C09](C09-applied.json), [C10](C10-applied.json), [C11](C11-applied.json), [C12](C12-applied.json), [C13](C13-applied.json), [C14](C14-applied.json) and [C15](C15-applied.json) resolved all 132 clear findings and applied 58 additional changes. The [verified release](C01-C15-release.json) contains [190 approved occurrences](C01-C15-substitutions.tsv) in 164 pairs. These include the S25 address at 14,299 and the S37 consonant at 13,401. The high-confidence pass subsequently corrected the vowel at 13,401. The tables below give the original counts. The [queue](queue.tsv) preserves the original context in both scripts, reasons, authorities, evidence and offsets.

| Stage | Groups | Occurrences |
|---|---|---:|
| [High-confidence corrections](clear.md) | C01–C15 | 132 |
| [Spelling and interpretation](judgment.md) | J01–J14 | 147 |
| [Source and layout questions](source-review.md) | S01–S46 | 1,402 |

The separate [хужалык comparison](J14-applied.json) covers 56 occurrences in 47 sentences outside the J14 edits. The [change log](S-auto-changes.tsv) records all 56 repairs. Each row and word number links to the original finding. Rows refer to the [29,546-pair baseline](../batch-15/inputs.json). Sample IDs remain the reference after any export changes.

The S groups sort related proposals together by spelling pattern and source form. Their labels describe possible repairs. Use the [checkpoint](../checkpoint.json) for current status. Evaluate the effect on conversion independently for each occurrence.

[Shared checkpoint](../checkpoint.json) · [Previous review](../review-6-10/README.md)

## High-confidence source repairs after S03

The [182 substitutions](S-auto-changes.tsv) affect both scripts in 161 sentences. The 116 queued repairs include two cases in which a corrected sentence exactly matches a parallel passage. The 66 related repairs cover the 56 хуҗалык forms, seven related names or words, the budget heading at 19,279, the charter at 21,161 and a repeated башка at 19,581. The [SQLite record](S-auto-applied.json) includes the backup, before and after hashes, scoped reviews and token changes. The changes were held for the final export.

- At 12,934 the restored reference to part 3.3 matches 19,148. At 14,644 and 19,581 the first башка follows саклаудан and the second modifies табигый ресурслардан. Removing only the third gives the parallel text at 20,734. These two additional duplicates brought the total to 30 new omissions.
- The [queue before retention review](S-auto-remaining.tsv) preserves original row and word numbers and baseline offsets. The SQLite offsets, resolved target offsets, SQLite token indices and context excerpts reflect this pass. Offsets and indices start at zero. The [checkpoint](../checkpoint.json) records all subsequent resolutions of the original source queue through this pass.
- The evidence column documents the source reading. The authority column explains how to transcribe it. Repairs inferred from grammar or parallel sentences are editorial decisions. The later retention review closed source-only questions without reconstructing the text.

## Source review after C15

Of the 1,402 original source and layout findings, C15 resolved one. The [decision log](OCR-decisions.tsv) covers the other 1,401. At that point the [remaining queue](OCR-remaining.tsv) listed all 147 J questions followed by 359 open S cases in 296 sentences. It excludes the 171 preserved readings and 871 repairs. The [SQLite change record](OCR-applied.json) includes the backup, before and after hashes, annotation changes and projected duplicate IDs. This table describes the initial pass. All questions have since been resolved.

| Source groups | Repaired | Preserved | Open |
|---|---:|---:|---:|
| S01–S05 · ж and җ | 195 | 0 | 32 |
| S06–S11 · missing or extra letters and ә | 189 | 2 | 34 |
| S12–S18 · separated endings, missing spaces, ө and dashes | 118 | 123 | 21 |
| S19–S25 · names, breaks, ү, ң, symbols and digits | 109 | 44 | 62 |
| S26–S41 · case, other letters and wording | 260 | 1 | 118 |
| S42–S46 · fragments and uncertain readings | 0 | 1 | 92 |
| **Total after C15** | **871** | **171** | **359** |

The repairs use local syntax and parallel passages. They are editorial judgments without comparison to original page images. For example, the list of graves and bushes in row 13,348 follows the wording with `газоннарга` in row 6,806. A similar parallel at 5,810 suggests `палаткалар` for `pKazaklarki` in 10,113, but the surviving letters give too little support for replacing the whole string. The [written-form policy](../../../DATASET_CARD.md#L95) supports keeping visible breaks and detached endings where the target accounts for both pieces.

The 871 repairs affect 572 sentences. Eight leave the Latin spelling unchanged. The §65 reduction in `авиатранспортта → aviatransporta` has a single occurrence approval. Three prior approvals for damaged forms were retired. Full source and resolved target checks covered all 996 sentences in the remaining S and J queues at the start of this pass.

Rows and word numbers refer to the audit baseline and start at one. Use the C15 release as the baseline for substitutions. The two TSV files give zero-based source and target offsets before these repairs, plus adjusted SQLite source offsets, token indices and resolved target offsets after them. Original contexts and proposals are historical. The decision log uses the released `kup` for the then-open vowel at 13,401. In the release ledger, updated offsets account for all prior substitutions within each sentence.

The initial source repairs created 27 exact duplicates. The J14 repair at 13,616 added one more, matching 23,708. The exporter kept sent_014014 and skipped sent_024150. The subsequent source pass added the last two duplicates. SQLite retains every ID.

## High-confidence corrections

| Group | Topic | Occurrences | Pairs |
|---|---|---:|---:|
| [C01](clear.md#c01) | Dative -qa after personal names and a fortress name | 3 | 3 |
| [C02](clear.md#c02) | Hectares in land records and area tables | 5 | 2 |
| [C03](clear.md#c03) | Learned stems with ğ and the hamza in бинаән | 12 | 11 |
| [C04](clear.md#c04) | Crying verbs, years and glides across breaks | 8 | 5 |
| [C05](clear.md#c05) | Consonants in stems with nonstandard or interrupted spelling | 8 | 8 |
| [C06](clear.md#c06) | Compound boundaries, initial vowels and detached endings | 9 | 9 |
| [C07](clear.md#c07) | Russian nouns in -ие and their inflections | 12 | 12 |
| [C08](clear.md#c08) | Russian plural adjectives and participles | 7 | 7 |
| [C09](clear.md#c09) | Russian -ия and ц in citations | 10 | 9 |
| [C10](clear.md#c10) | Personal names, places and regional names | 11 | 10 |
| [C11](clear.md#c11) | Established ё readings in names and loans | 7 | 6 |
| [C12](clear.md#c12) | Personal initials, publication titles and abbreviations | 13 | 9 |
| [C13](clear.md#c13) | Letters from other scripts in words and headings | 9 | 9 |
| [C14](clear.md#c14) | Lookalike initials and abbreviations | 8 | 6 |
| [C15](clear.md#c15) | Formula labels, numbers and educational notation | 10 | 5 |

## Spelling and interpretation

| Group | Topic | Occurrences | Pairs |
|---|---|---:|---:|
| [J01](judgment.md#j01) | Tatar surnames, recurring families and patronymics | 13 | 13 |
| [J02](judgment.md#j02) | Given names and names from other languages | 14 | 13 |
| [J03](judgment.md#j03) | Names and terms with competing k, q, g and ğ | 12 | 12 |
| [J04](judgment.md#j04) | Names with uncertain vowels or glides | 10 | 7 |
| [J05](judgment.md#j05) | Soft signs, vowels and consonants in other names | 7 | 7 |
| [J06](judgment.md#j06) | Possible ё in personal names | 11 | 11 |
| [J07](judgment.md#j07) | Possible ё in places and further surnames | 9 | 7 |
| [J08](judgment.md#j08) | Russian labels, titles and uses of ц | 11 | 11 |
| [J09](judgment.md#j09) | Learned words, occupational terms and historical variants | 12 | 11 |
| [J10](judgment.md#j10) | Glides and vowel sequences | 8 | 8 |
| [J11](judgment.md#j11) | Initials in context | 12 | 11 |
| [J12](judgment.md#j12) | Abbreviations, labels and list letters | 8 | 8 |
| [J13](judgment.md#j13) | Letter names and teaching examples | 9 | 4 |
| [J14](judgment.md#j14) | Mixed alphabets and source substitutions | 11 | 9 |

## Source and layout questions

| Group | Topic | Occurrences | Pairs |
|---|---|---:|---:|
| [S01](source-review.md#s01) | Printed ж in place of җ · 1 of 5 | 48 | 41 |
| [S02](source-review.md#s02) | Printed ж in place of җ · 2 of 5 | 48 | 42 |
| [S03](source-review.md#s03) | Printed ж in place of җ · 3 of 5 | 48 | 43 |
| [S04](source-review.md#s04) | Printed ж in place of җ · 4 of 5 | 48 | 44 |
| [S05](source-review.md#s05) | Printed ж in place of җ · 5 of 5 | 35 | 33 |
| [S06](source-review.md#s06) | One missing or extra letter · 1 of 4 | 32 | 31 |
| [S07](source-review.md#s07) | One missing or extra letter · 2 of 4 | 32 | 30 |
| [S08](source-review.md#s08) | One missing or extra letter · 3 of 4 | 32 | 31 |
| [S09](source-review.md#s09) | One missing or extra letter · 4 of 4 | 23 | 23 |
| [S10](source-review.md#s10) | Proposed ә in the source · 1 of 2 | 48 | 38 |
| [S11](source-review.md#s11) | Proposed ә in the source · 2 of 2 | 58 | 45 |
| [S12](source-review.md#s12) | Separated endings · 1 of 2 | 48 | 38 |
| [S13](source-review.md#s13) | Separated endings · 2 of 2 | 37 | 34 |
| [S14](source-review.md#s14) | Missing spaces · 1 of 2 | 32 | 29 |
| [S15](source-review.md#s15) | Missing spaces · 2 of 2 | 35 | 33 |
| [S16](source-review.md#s16) | Proposed ө in the source | 63 | 49 |
| [S17](source-review.md#s17) | Dashes between clauses, labels and names · 1 of 2 | 32 | 22 |
| [S18](source-review.md#s18) | Dashes between clauses, labels and names · 2 of 2 | 15 | 14 |
| [S19](source-review.md#s19) | Names and capitalized text | 39 | 31 |
| [S20](source-review.md#s20) | Hyphen breaks | 38 | 28 |
| [S21](source-review.md#s21) | Proposed ү in the source | 36 | 31 |
| [S22](source-review.md#s22) | Extra spaces between parts of a word | 34 | 33 |
| [S23](source-review.md#s23) | Printed н in place of ң | 33 | 31 |
| [S24](source-review.md#s24) | Source checks with unchanged Latin spelling | 20 | 17 |
| [S25](source-review.md#s25) | Numbers and adjacent text | 16 | 15 |
| [S26](source-review.md#s26) | Capitalization | 5 | 5 |
| [S27](source-review.md#s27) | Other single letter substitutions · 1 of 6 | 32 | 28 |
| [S28](source-review.md#s28) | Other single letter substitutions · 2 of 6 | 32 | 31 |
| [S29](source-review.md#s29) | Other single letter substitutions · 3 of 6 | 32 | 28 |
| [S30](source-review.md#s30) | Other single letter substitutions · 4 of 6 | 32 | 32 |
| [S31](source-review.md#s31) | Other single letter substitutions · 5 of 6 | 31 | 29 |
| [S32](source-review.md#s32) | Other single letter substitutions · 6 of 6 | 12 | 11 |
| [S33](source-review.md#s33) | Other damaged or variant wording · 1 of 7 | 20 | 18 |
| [S34](source-review.md#s34) | Other damaged or variant wording · 2 of 7 | 20 | 19 |
| [S35](source-review.md#s35) | Other damaged or variant wording · 3 of 7 | 20 | 18 |
| [S36](source-review.md#s36) | Other damaged or variant wording · 4 of 7 | 20 | 20 |
| [S37](source-review.md#s37) | Other damaged or variant wording · 5 of 7 | 20 | 19 |
| [S38](source-review.md#s38) | Other damaged or variant wording · 6 of 7 | 20 | 20 |
| [S39](source-review.md#s39) | Other damaged or variant wording · 7 of 7 | 20 | 17 |
| [S40](source-review.md#s40) | Other vowel substitutions · 1 of 2 | 32 | 30 |
| [S41](source-review.md#s41) | Other vowel substitutions · 2 of 2 | 31 | 29 |
| [S42](source-review.md#s42) | Uncertain reconstructions and fragments · 1 of 5 | 20 | 19 |
| [S43](source-review.md#s43) | Uncertain reconstructions and fragments · 2 of 5 | 20 | 19 |
| [S44](source-review.md#s44) | Uncertain reconstructions and fragments · 3 of 5 | 20 | 20 |
| [S45](source-review.md#s45) | Uncertain reconstructions and fragments · 4 of 5 | 20 | 20 |
| [S46](source-review.md#s46) | Uncertain reconstructions and fragments · 5 of 5 | 13 | 13 |

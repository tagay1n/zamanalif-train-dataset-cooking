# Batch 22 · second of five before review

[Inputs and hashes](inputs.json) match batch 21. The 29,515-pair export remains in physical JSONL order after selection and deduplication. No edits to training inputs, export, policy or code. Decisions remain open until the end of batch 25.

| Measure | Count or range |
| --- | ---: |
| Rows | 20,994–21,993 |
| Stable IDs at the ends | sent_021444 – sent_022447 |
| Pairs reviewed in sequence and matched by ID to SQLite | 1,000 |
| Word occurrences on each side | 40,706 |
| Internal hyphen boundaries | 423 |
| Unresolved alignment questions | 0 |
| Clear Latin corrections | 14 in 14 pairs |
| Interpretation and rule questions | 11 in 10 pairs |
| Possible source boundary repair | 1 in 1 pair |
| All findings | 26 in 25 pairs |
| Additional comparisons outside this batch | 5, excluded from these totals |

[Coverage](coverage.tsv) records counts, alignment, open word positions and a brief contextual check for each sentence. [Findings](findings.tsv) gives each affected occurrence, both contexts, reading, authority and any external evidence. Each of the two occurrences of Енабердино has its own entry. Two other questions each span two words, the initials at 21,027 and a possible duplicated segment at 21,234. Thus 26 findings cover 28 positions. Rows and word positions start at one. Character offsets start at zero in decoded Unicode text and identify the anchor. [Comparisons](comparisons.tsv) records separate follow-ups outside this batch and confers no additional sentence coverage.

## How the pairs were checked

- The [reference PDF](../../../docs/Latin%20grafikası%20nigezendä%20tatar%20alfavitın%20torğızu%20turında.pdf) and the [dataset card](../../../DATASET_CARD.md) govern spellings. Complete pairs were read in order, including repeated phrases, ordinary words, initials and individual hyphen components. A second check compared whole words, components, related stems and endings across the export. Letter patterns, mixed scripts, abbreviations, names, omitted ё, glides and consonant clusters were rechecked against their contexts.
- [Mechanical checks](preflight.json) used letter sequences including abbreviations, Roman numerals and alphabetic suffixes next to numbers. Digits alone and punctuation are excluded. Internal hyphens and apostrophes stay inside the word. All word positions, surrounding separators and hyphen boundaries correspond. No conversion introduced an omission, addition, join or split. Printed breaks such as харак- терлы at 21,462 and both joined советәгъза forms at 21,729 are carried through. A copied typo alone did not trigger a finding.
- All source strings match SQLite. Resolving the annotations read-only under the manifest choices reproduced 999 complete targets exactly. In row 21,170, sent_021620, word 6, the [approved change](../repeat-16-20/Baltic-applied.json) from Baltıyk to Baltıyq accounts for the only difference, including unchanged surrounding text. Excluded from the 14 new corrections.

## Clear proposals saved for review

| Context | Rows | Latin changes |
| --- | --- | --- |
| Tatar endings | 21,018 · 21,691 · 21,856 | kladovoye → kladovoyı, yendäge → endäge, analizlasak → analizlasaq |
| Names and place names | 21,198 · 21,577 · 21,807 · 21,868 | Pletneva → Pletnyova, Färvazetdinov → Färwazetdinov, Afganstanda → Afğanstanda, Mäsgüt → Mäsğüt |
| Expanded initials and abbreviation | 21,265 · 21,693 · 21,975 | Ğ → G, K → Q, AW → AU |
| Recoverable stems and mixed letters | 21,289 · 21,378 · 21,553 · 21,672 | Qa → Ka, üzeşçänleğan → üzeşçänlegan, P → R, apasında → arasında |

## Decisions to revisit

- Four initial groups remain provisional at 21,027, 21,065, 21,105 and 21,484. The two surname questions are at 21,205 and 21,365. The village Булдырь at 21,503 has competing etymologies. The two mentions of Енабердино at 21,895 repeat the [earlier open reading](../review-6-10/judgment.md#j02). The official bilingual catalog identifies the village but does not settle the initial vowel.
- At 21,358 and 21,705, review һәлак together with 20,125. The Academy examples support retaining hälaq in the verbal expression. The final q still warrants an explicit explanation against §39(b).
- At 21,234, the repeated ват across the possible surname boundary may teach a false split and competing consonants. Keep the pair pending identification of the speaker. Elsewhere, faithful OCR variants such as the two differently printed initials in Жирләрне and җирләрне at 21,722 were left alone. Apparent clipping was handled on the Latin side when the intended stem consonant was recoverable.

## Context checks retained

- At 21,660 and 21,678 the revolution takes Oktyabrʼ. Calendar dates such as 21,709 take oktäbr-. At 21,760, the inspector is Yegorovqa in the dative. The village component in 7,614 takes -ovka. Compare the village Андреевка at 21,560.
- At 21,835 Kazaklar names a place. At 21,658 kazak refers to Cossack service. The population list at 16,822 refers to Kazakhs, qazaqlar. The country name in 21,739 has Mongoliä, unlike the ethnonym monğol. In 21,827 and 21,917 Bolgariä is the modern European country. The historical title at 1,301 concerns Volga Bulgaria, Bolğariä.
- The journal title at 21,792 has Russian coordination and agreement, so Tsenoobrazovaniye and normirovaniye fit. In 21,885 a single official holds one post, hence upolnomoçennıyı. At 21,965 Tatar язык булмас gives yazıq, distinct from русский язык in 507.
- The deathbed context supports [ясин → yäsin](https://speak.tatar/tt/dict/tat-rus/yasin-i/) at 21,719. In 21,966, [the pronunciation dictionary](https://gramota.ru/storage/public/normdicts/orfoepicheskij_slovar.pdf#page=10) gives a soft д and glide in адъюнкт. Under §35 keep adʼyunktı. Similarly the [entry for конъюнктура](https://ruslang.ru/sites/default/files/doc/normativnyje_slovari/orfoepicheskij_slovar.pdf#page=525) supports konʼyunkturanı at 21,067. The short form in 9,804 merits comparison.

[Checkpoint](checkpoint.json) · Next row 21,994, sent_022448. 7,522 pairs remain. Repeat the [near-duplicate check](../near-duplicates-after-15/README.md) after the full scan.

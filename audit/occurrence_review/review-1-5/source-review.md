# Deferred source questions from batches 1–5

The 12 occurrences below were deferred from [J14](judgment.md#j14) and [J15](judgment.md#j15). These groups are for separate review of the printed source and its paired Latin reading. S01 and S02 are applied. S03 was retained unchanged. S04 is excluded from training. All 12 decisions are complete. The [release verification](J01-S04-release.json) covers all groups. Export status in individual entries below refers to the time of application.

<a id="s01"></a>

## S01 · Three source character corrections

**[Applied and verified all three pairs](S01-applied.json).** The [original proposal](S01-review.tsv) uses C01–C18 release offsets. The source and target changes preserve the earlier J14 corrections. Only tokens 58 in row 3193 and 22 in row 3669 changed in the annotation lists. The numeral in 3601 falls between tokens. No new export. The [card](../../../DATASET_CARD.md#L93) normally preserves digits and punctuation. Correcting both sides together avoids teaching a digit or slash as a letter.

| Row · word | Sample | Printed → proposed source | Current → proposed Latin |
|---|---|---|---|
| 3193 · 58 | sent_003450 | Токранов И. 3. → Токранов И. З. | Toqranov İ. 3. → Toqranov İ. Z. |
| 3601 · 2 | sent_003868 | Углерод (/V) оксиды → Углерод (IV) оксиды | Uglerod (/V) oksidı → Uglerod (IV) oksidı |
| 3669 · 23 | sent_003939 | Ф30 мәктәпләренә → ФЗО мәктәпләренә | F30 mäktäplärenä → FZO mäktäplärenä |

- **3193.** The [teacher list on page 126](https://tatkniga.ru/upload/oldbook/pdf/2866.pdf#page=126) gives И. З. in the page text and shows the initial in the scan. Use the [personal initials rule](../../../DATASET_CARD.md#L389). The list differs in other details. No other names or text were added.
- **3601.** The footnote identifies carbon dioxide as углекислый газ. A [Tatar chemistry textbook](https://djvu.online/file/dB1VN5qVo3Wmn) gives углерод (IV) оксиды. Replace the slash with Latin capital I and retain V as a [Roman numeral](../../../DATASET_CARD.md#L396). The reading is inferred from the compound and standard notation.
- **3669.** The pairing with vocational schools matches ФЗО мәктәпләренә in row 3010 and ФЗО мәктәпләреннән in 1519. Replace digits 3 and 0 with Cyrillic З and О. The [card entry for ФЗО](../../../DATASET_CARD.md#L867) gives FZO.

<a id="s02"></a>

## S02 · Scientific notation

**[Applied all six corrections](S02-applied.json)** from the [review list](S02-review.tsv) in 3521 and 4609. Both complete pairs matched exactly after reopening SQLite. Token 35 in 3521 now contains ε. All five changes in 4609 fall between annotated tokens. No new export. The [scientific symbol decision](../../../DATASET_CARD.md#L396) supports preserving conventional notation on both sides. The approved symbols are editorial reconstructions. I could not verify the exact typography against the original pages.

| Row · word | Sample | Source | Current Latin | Proposed source and Latin |
|---|---|---|---|---|
| 3521 · 36 | sent_003785 | (б) | (b) | (ε) |
| 4609 · 16 | sent_004899 | (J) | (J) | (I) |
| 4609 · 18 | sent_004899 | озынлыгына (/) | ozınlığına (/) | (l) after the unchanged word |
| 4609 · 22 | sent_004899 | (Z?) | (Z?) | (B) |
| 4609 · 35 | sent_004899 | I-Bl | I-Bl | IBl |
| 4609 · 36 | sent_004899 | sina | sina | sin α |

- **3521.** The earlier (b) marks the fraction of time the compressor runs. Leave it unchanged. The later (б) denotes the refrigeration coefficient. The [Institute of Thermophysics lecture, p. 2](https://www.itp.nsc.ru/msmakarov/papers/000072/000072.pdf#page=2) and [a refrigeration engineering article](https://elib.spbstu.ru/dl/2/j24-589.pdf/download?lang=en#page=11) use Greek ε for this quantity. Row 6603 supplies the same term without a symbol. The approved ε keeps the quantities distinct. Preserve the existing t — f(h), W, Q0 and the word break in җитештер үчәнлекнең. The separate list label б) still yields b).
- **4609, five linked readings.** The prose specifies current, conductor length and magnetic induction. It names vector B, and the formula itself already has I and Bl. [OpenStax §22.7](https://openstax.org/books/college-physics-2e/pages/22-7-magnetic-force-on-a-current-carrying-conductor) confirms the product. [Physics.ru](https://physics.ru/courses/op25part2/content/chapter1/section/paragraph16/tsol2.html) uses the same factor order and α for the angle. Use capital I for current, lowercase Latin l for length, and B for induction. Replace the full expression `F = I-Bl sina` with `F = IBl sin α`, keeping the surrounding asterisks, period, line breaks and equation number. The spacing and α are conventional choices.

<a id="s03"></a>

## S03 · Consonant labels in a Tatar grammar lesson

**[Retained both labels as printed](S03-retained.json)** by explicit request. Row 4819, sent_005112, keeps к, г, п → q, g, p. No edits to either side. The [original proposal](S03-review.tsv) and its rationale below are preserved for reference.

| Word | Current source | Proposed source | Current Latin | Proposed Latin | Example |
|---|---|---|---|---|---|
| 5 | к | къ | q | q | ак – ага → aq – ağa (§20) |
| 6 | г | к | g | k | түк - түгә → tük - tügä (§19) |

The sentence names three voiceless consonants that become voiced before a vowel. Its examples show q → ğ, k → g and p → b, in that order. The existing г is already voiced. Keep п → p and тап – таба → tap – taba (§25). Keep the examples, separators and the rest of the sentence exactly as printed.

The draft's §§19, 20 and 25 specify the Latin alternations. [Kazan Federal University teaching materials, p. 75](https://kpfu.ru/staff_files/F40006698/Programmy.pdf#page=75) distinguish the Cyrillic sound labels къ, к and п. Row 8365 independently uses к- and къ- for k- and q- in a linguistic explanation. That later row is comparison only. The proposed къ, к, п follows the example order here. This reconstructs the intended labels without claiming to reproduce a verified original page.

<a id="s04"></a>

## S04 · Interleaved text in row 4573

**[Exclusion applied](S04-applied.json).** The exporter skips [this pair](S04-review.tsv) only when both the ID and exact source text match. The original source and annotations remain in SQLite. No new export.

- **4573 · 20, sent_004861.** The [original finding](../batch-5/findings.tsv#L72) is anchored at сугыш → suğış in «Спорт-челәренә каршы сугыш- чылар көнендәге парадта лар арасында». The local spelling is sound. Both sides match the release in SQLite, with 40 word occurrences and six internal hyphens on each side.
- **Reading order.** In «Карел муе- тергә куеп, кышкы сезон-нында» the ending нында appears to belong to муе-, yielding Карел муенында. In «физкуль- нең спортчыларның күбесе тура-спорт», joining физкуль- with тура-спорт would yield физкультура-спорт. The intervening words fit a different clause. Similarly, чылар may complete Спорт- while лар may complete сугыш-. These are possible reconstructions only.
- **Decision.** The [card](../../../DATASET_CARD.md#L93) allows preserving everyday typos and excluding severe extraction errors. Here simply joining adjacent fragments would risk teaching false word boundaries. No verified page image was located. The [upstream collection](https://huggingface.co/datasets/yasalma/tt-structured-content) lists internal document IDs and extracted text. The local ID aa57a12596ea363c26a6bfe2cdcdcdb3 has no other sample in SQLite. Retaining the pair unchanged would preserve the noise. Reconstructing the columns would require evidence about their order and missing text.
- **Verification.** The filter matched only sent_004861. The [verified release](J01-S04-release.json) contains 29,550 pairs. Comparison by stable ID confirmed only sent_004861 was omitted. The next unreviewed sentence is sent_005298 at row 5,000.

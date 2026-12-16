# Batch 26 · first of five before review

Rows **24,993–25,992**, `sent_025465` through `sent_026465`, in the [29,514-pair release](inputs.json). The exclusion of `sent_021013` moved the last reviewed ID from row 24,993 to 24,992. The new range starts at its successor. No data changes were made.

| Measure | Result |
| --- | ---: |
| Complete sentence pairs | 1,000 |
| Word occurrences assessed per side | 40,343 |
| Internal hyphen boundaries | 426 |
| Clear corrections | 8 |
| Reading questions | 6 |
| Possible source repairs requiring judgment | 4 |
| Pairs with findings | 18 |
| Unresolved alignment questions | 0 |

[Coverage](coverage.tsv) gives a context note, counts and open word positions per pair. [Findings](findings.tsv) gives the one-based word numbers, zero-based character offsets, both contexts, proposals, reasons and evidence. [Checkpoint](checkpoint.json) · [SQLite verification](preflight.json)

## Scope and alignment

I read both sides of each pair in export order. The read-only SQLite check matched all 1,000 source texts and resolved targets using the manifest choices. Initials, Roman numerals and alphabetic fragments count as occurrences. Standalone numbers and punctuation do not. Hyphenated words count once and each component was checked individually. There were no conversion-induced additions, omissions, splits or joins. The word counts, separators and hyphen boundaries matched throughout.

At 25,100 `чыгыш-докладларынкуллану → çığış-dokladlarınqullanu` preserves the join, as does `Үрнәкавыл → Ürnäkawıl` at 25,318. The break in `ту / рыдан → tu / rıdan` at 25,468 and the separated `өн- дәү → ön- däw` and `Җиңү- гә → Ciñü- gä` at 25,766 carry through on both sides. These cases teach the visible correspondence and need no cleanup.

## Proposals held for review

Six target spellings stand out. The detached endings at 25,077 and 25,374 should read `äse` and `endä`. The surname dative at 25,180 matches `Ryabovqa` at 4,928. The literature task at 25,238 matches label C in the same source at 18,896. The [village identification](https://tatarica.org/tat/razdely/municipalnye-obrazovaniya/municipalnye-rajony/kukmorskij-rajon-1/koshkino) and the card’s treatment of variant place names support `Kukşel` at 25,351, preserving the printed у. At 25,889 the written Ж in ЯЖК supports J in `YJK`.

Two clear source issues would teach misleading mappings. At 25,288 the other two mentions of ОК support replacing Қ with К while leaving OK intact. At 25,467 Greek ΤΟΠ obscures ТӨП in the phrase төп фикерен. Restore both sides together if approved.

Four further source questions concern a false conjunction reading, two competing forms of the same noun within one sentence, and two abbreviations that conflict with their expansions. Literal transliteration is possible in all four, so they remain separate from clear corrections. Six reading questions concern the roster surname, two initials, the recipient Дегтяренка, the possible Russian heading Положения and the first component of Карамас-Пельга. No unresolved case was normalized.

## Consistency checks

The [variant table](variants.tsv) covers all 56 batch keys with multiple Latin forms in the full export. It includes whole words and individual hyphen components. The index covers 11,672 distinct batch keys and 124,324 overall, with no row skipped for alignment. Cyrillic keys are lowercased, Latin keys distinguish I/ı from İ/i, and soft hyphens are ignored for comparison. Each cell lists counts and a representative row, with the in-batch word number after the dot. I also checked related inflections, shared stems, name variants, initials, mixed alphabets and possible omitted ё. The [comparison file](comparisons.tsv) records 53 examples from 44 outside rows. These add no coverage.

- Both village mentions at 25,974 take Rostovka. The destination at 1,663 is Rostovqa. In 24,994 the legal instrument is aktı, while the water at 25,234 flowed, aqtı.
- КФУ refers to the university at 25,401 and a local service point at 25,419. QFU and KFU follow the corresponding expansions. The administrative form Казахстан at 25,745 and 25,781 follows the other 51 exact occurrences of Kazaxstan. The distinct written Казакъстан at 25,738 follows Qazaqstan.
- For personal initials the external records supply names. The dataset card determines the letters. Compare [Илдус Камил улы](https://kpfu.ru/portal/docs/F364156713/Tom.20_._.1._2023_.pdf#page=62) at 25,106, [Михайлова’s patronymic](https://rais.tatarstan.ru/file/laws/laws/laws_460701.pdf#page=47) at 25,182 and [Кадрия Фатхуллова](https://kpfu.ru/main?p_id=10782&p_lang=&p_pub_type=29&p_type=9) at 25,626. For 25,221 the [district listing](https://zelenodolsk.tatarstan.ru/20/administer/execute_commitee/structure.htm?department_id=25823) supports a provisional V but leaves the local patronymic reading open.

Resume at row **25,993** (`sent_026466`) after rechecking the hashes. Review the accumulated findings after batch 30. Repeat the near-duplicate screen after the final sentence.

# Batch 27 · second of five before review

The [input record](inputs.json) identifies the release, order, stable IDs, SQLite mapping and five SHA-256 hashes. They match batch 26. This scan covers **25,993–26,992** inclusive, `sent_026466` through `sent_027469`. No corrections have been applied.

| Measure | Count |
| --- | ---: |
| Complete sentence pairs | 1,000 |
| Source word occurrences checked | 40,500 |
| Latin word occurrences checked | 40,500 |
| Internal hyphen boundaries | 383 |
| Clear corrections | 12 |
| Reading questions | 6 |
| Possible source repairs requiring judgment | 6 |
| Rows with findings | 24 |
| Unresolved alignment questions | 0 |

[Coverage](coverage.tsv) · [Findings](findings.tsv) · [SQLite verification](preflight.json) · [Checkpoint](checkpoint.json)

## Scope and counting

I read the complete pairs in order and checked individual occurrences, including repeated clauses and each part of hyphenated words. The read-only SQLite checks matched both sides of all 1,000 records. Word counts, boundaries, separators and hyphens agree between the two sides. There were no conversion-induced additions, omissions, splits or joins.

The count includes initials, Roman numerals and alphabetic fragments. Standalone numbers and punctuation do not count. A word with internal hyphens counts once. The findings use one-based word numbers and zero-based character offsets. Each finding counts once even when it concerns multiple source words. The 24 findings cover 27 source positions because 26,153 spans words 40–42 and 26,506 spans 38–39. The coverage file lists all affected word numbers. The findings file gives both spans and both contexts.

## Clear proposals held for review

- **Seven Latin edits.** Restore internal e at the clipped openings of 26,250 and 26,768. Use `yen` in the Chuvash newspaper title at 26,476. Use `Kontseptsiya` in the Russian heading at 26,661, `Suraqov` for the named deputy minister at 26,700 and `sberejeniye` for the Russian gloss at 26,722. Read `ком- муналь-көнкүреш` at 26,814 as `kom- munalʼ-könküreş`, preserving the break. The ordinary noun for sand at 24 and 193 remains `qom`.
- **Two Cyrillic edits.** In 26,344 and 26,503 the Latin k is already correct. Restoring к in берләшкән and көндәлек would remove misleading қ → k examples. The қ → q in Қытай and Қызыл is consistent with the intended sound.
- **Three paired repairs.** In 26,153 a broken plural genitive produces a spurious year word. In 26,253 an initial ң would teach an onset excluded by §24. In 26,389 a lost space changes the reading of ераклыкны. After the proposed repair to 26,153 the only remaining difference from 13,268 (`sent_013666`) on each side would be the dash and space after the first word. Include this pair in the near-duplicate screen after the full scan.

[Tatmedia](https://tatmedia.ru/smitatmedia/) identifies the parallel newspaper names. The [Chuvash lesson](https://ru.chuvash.org/wiki/%D0%9F%D0%B5%D1%80%D0%B2%D1%8B%D0%B9%20%D1%83%D1%80%D0%BE%D0%BA) gives the initial sound in ен. PDF §§8 and 33 determine the rendering. The [Bashkir interview](https://bash.news/amp/bash/news/222797) supplies the full name and title of Ирек Искәндәр улы Сураҡов. The distinction between к and ҡ supports q under §§19–20 and the card’s Bashkir name precedent.

## Judgment and source noise

The six reading questions concern Науметова, Бирючевка, Хмелев, веретенной, Мөбарәков and the unexpanded Г. before Исмәгыйлов. The same auditor at 577 should be considered with 26,852. The evidence and limits for each are in the findings.

Six possible source issues are separate from conversion errors. The splits in бир ргә and the uncertain YO abbreviation could affect segmentation or the choice of alphabet. In the other four cases a damaged word competes with the intended finance term, council name, laboratory assignment or milk quantity in the same context. The output follows the printed letters. Retain these unless the specific false contrast warrants a paired repair. No general spelling cleanup is proposed.

The joins in 26,398, 26,481, 26,626, 26,669 (twice), 26,785, 26,844 and 26,988 preserve the relevant parts on both sides. The broken forms `би-згәк` at 26,771 and `техно- логик` and `булдыру- дан` at 26,814 preserve their stem readings. Mixed `караp` in 26,871 requires `qarar` before кабул итү. The printed ending in `кыйммәтle` at 26,956 already gives the expected le.

## Consistency checks

The [variant table](variants.tsv) covers all 57 batch keys with multiple Latin forms. The comparison index included whole words and individual hyphen components, with 11,381 distinct keys here and 124,324 across all 29,514 export rows. Case folding distinguishes Latin I/ı from İ/i. Soft hyphens are ignored for comparison. Counts include a representative row, with the batch word number after the dot. I also compared related inflections, shared stems, initial expansions, possible omitted ё, script changes and printed breaks. [Comparison records](comparisons.tsv) give 89 occurrences in 81 outside rows. None adds coverage.

- КФУ in municipal services at 26,222 and 26,363 gives KFU. The university at 26,371 and 26,777 gives QFU. The two Күкшел mentions at 26,180 support the k sounds in batch 26’s Кукшел question.
- At 26,516, Учредительное собрание followed by тарафыннан patterns with 1,243 and 4,440. The Russian bibliographic title at 5,791 takes sobraniye. At 26,098 and 26,884 the parentheses give alternative administrative categories. At 26,722 the parenthesis translates the preceding Tatar term.
- Personal initials follow the name. See [Гомәр Девишев](https://intertat.tatar/news/zb-kstanny-un-m-sh-r-tatary-5726193) for 25,999, [Гульшат Раисовна Галиуллина](https://kpfu.ru/main?p_id=10769) for 26,001, [Камил Дәүләтшин](https://kitaphane.tatarstan.ru/file/kitaphane/File/%D0%9C%D0%B0%D1%83%D0%BB%D0%B0%20%D0%9A%D0%BE%D0%BB%D1%8B%D0%B9%20%D0%BD%D0%B0%20%D1%81%D0%B0%D0%B9%D1%82%20%281%29.pdf#page=155) for 26,412 and [Нәҗип Гаяз улы Җиһанов](https://tatarica.org/tat/razdely/kultura/iskusstvo/muzyka/personalii/ianov-nip-gayaz-uly) for 26,454. None of the four other Исмәгыйлов records establishes the first name at 26,953.

Resume batch 28 at **26,993** (`sent_027470`) after rechecking the hashes. Review the accumulated findings after batch 30. The current export has 2,522 pairs left.

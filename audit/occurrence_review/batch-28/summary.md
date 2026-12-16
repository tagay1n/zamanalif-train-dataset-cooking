# Batch 28 · third of five before review

Reviewed rows **26,993–27,992**, from `sent_027470` through `sent_028471`. The [input hashes and ordering](inputs.json) match batch 27. All 1,000 pairs matched their [SQLite records](preflight.json). Findings are proposals. No data or conversion changes were applied.

| Measure | Count |
| --- | ---: |
| Complete pairs | 1,000 |
| Source words checked | 40,223 |
| Latin words checked | 40,223 |
| Internal hyphen boundaries | 408 |
| Clear corrections | 12 in 11 pairs |
| Reading questions | 6 |
| Source or layout questions | 2 |
| Distinct pairs with findings | 19 |
| Unresolved alignments | 0 |

## Coverage and alignment

[Coverage](coverage.tsv) follows export order. Counts include letter-bearing tokens, initials, abbreviations, and Latin words. Punctuation and numbers were checked separately. A hyphenated word counts once. Each component was read in context. The source and target have the same token boundaries throughout. No word was added, omitted, joined or split by conversion. In 27,884 the Latin side drops two discretionary U+00AD breaks inside words 5 and 26, giving torıp and suğışnı. Both words are complete.

The printed break in 27,540 preserves two tokens on each side but changes the reading of the second. In 27,474 the HTML fragment already occurs on both sides. These two findings span two source words each, so 20 [findings](findings.tsv) cover 22 source positions. Word positions are one-based, character offsets zero-based. The first token anchors each span.

## Clear proposals

- **Eight Latin corrections** cover бишеллык in 27,219, both occurrences of оппозиция in 27,466, the given-name initial in 27,490, комисси- ясенә in 27,540, Касай in 27,606, CCP in 27,754 and the stem consonant of мәгүлүматларны in 27,965. Keep the printed vowels in the last word.
- **Two paired repairs** restore Созинов and үзләштерү in 27,037 and 27,058. Latin lookalikes otherwise change the surname’s first sound and the word-final vowel.
- **Two Cyrillic repairs** replace Қ with К in Қантның and Қапиталистлар in 27,324 and 27,651. The current Latin K is correct. By contrast Қызыл, Қазан and ашлыҡ have the expected q in 27,244, 27,263 and 27,299.

## Questions for review

- Four possible omitted ё readings involve Бирючевка, Королеваны, Фомичев and Кормачевка. Review 27,135 with 26,463 as one place-name question. Other people with the same surname cannot establish an individual reading.
- The institutional title in 27,148 leaves the status of Созидание open. In 27,865 the patronymic supports Marsel, with less evidence than for the director in 27,806 and 27,921.
- Decide whether the damaged table and declaration in 27,474 should remain eligible and whether the isolated hard sign in Иътисад in 27,912 warrants a paired repair. Plain spelling errors and unusual spacing were left alone where the target follows the source.

## Consistency checks

Compared complete words and hyphen components against all 29,514 pairs. The [variant index](variants.tsv) covers all 64 batch keys with multiple folded targets among 11,255 distinct batch keys and 124,324 export keys. The checks also compared related forms across suffixes, printed breaks and shared stems. The [105 comparison occurrences](comparisons.tsv) in 91 other rows add no coverage.

- In 27,466 Рабочая agrees with the bare Russian noun. Compare 4,492, where the noun carries a Tatar suffix, and 27,843, where the whole name is Tatar. The same contextual distinction separates university QFU in 27,752 from service-centre KFU in 27,841 and 27,962.
- The [guardianship directory](https://ieml.ru/podrazdeleniya-universiteta/yuridicheskaya-klinika/pravovoy-navigator/Putevoditel-vypusknika-2022.pdf#page=58) and [district document](https://minjust.tatarstan.ru/file/pub/pub_2845662.pdf#page=44) support G in 27,490. [Tatarica](https://tatarica.org/tat/razdely/municipalnye-obrazovaniya/municipalnye-rajony/gere-rajony/kasaj) and the [Academy register](https://toponym.antat.ru/toponym/717) support comparing Касай with row 33. The spelling rules and evidence are recorded separately in the findings.
- Follow up the earlier CCP in 554 and Қант forms in 580 and 7,017. The short form конъюнктур in 9,804 also differs from the marked consonant in 27,500 and three other noun examples. These rows are outside the totals.

Resume at **27,993** (`sent_028472`) after checking input hashes. There are 1,522 pairs left, enough for batch 29 and a final 522. Review batches 26–30 together and repeat the deferred near-duplicate check after the full scan.

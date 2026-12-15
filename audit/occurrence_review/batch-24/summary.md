# Batch 24 · fourth of five before review

Rows **22,994–23,993**, sent_023454 through sent_024460, in the same 29,515-pair [export and reference snapshot](inputs.json) as batch 23. These are one-based physical rows after exact-pair deduplication in ascending stable ID order. No changes were applied.

| Measure | Result |
| --- | ---: |
| Complete sentence pairs | 1,000 |
| Word occurrences checked per side | 40,136 |
| Internal hyphen boundaries checked | 374 |
| Unresolved alignment questions | 0 |
| Clear Latin corrections | 8 in 8 pairs |
| Interpretation and spelling questions | 14 in 13 pairs |
| Possible source repairs | 4 in 4 pairs |
| Total judgment cases | 18 in 17 pairs |
| All findings | 26 in 24 pairs |
| Comparisons outside this batch, excluded above | 7 occurrences in 4 pairs |

[Coverage](coverage.tsv) gives counts, open positions and a context note per ID. [Findings](findings.tsv) gives both contexts, current and possible readings, evidence and authority per occurrence. Rows and word positions start at one. Character offsets start at zero in the decoded fields and point to the full spans, including the stray quote at 23,717. [Comparisons](comparisons.tsv) gives related occurrences without granting coverage. At 23,201 count the [earlier comparison](../batch-22/comparisons.tsv) only once by ID and word position.

## Checks

I read the pairs in order under the [reference PDF](../../../docs/Latin%20grafikası%20nigezendä%20tatar%20alfavitın%20torğızu%20turında.pdf) and [dataset decisions](../../../DATASET_CARD.md). I checked ordinary words, repetitions and each hyphen component. The second pass compared whole forms, components, related stems, inflections and written vowel variants across the export. It also checked letter sequences, mixed scripts, initials, abbreviations, proper names, omitted ё, case endings and consonant overlap.

The [SQLite check](preflight.json) used the manifest policy with a read-only connection. All 1,000 IDs and sources matched. Of the targets, 999 matched exactly. At 23,686, sent_024149, word 16, the only difference was the [already approved](../repeat-16-20/Baltic-applied.json) Балтыйк change from Baltıyk to Baltıyq. The rest of the target matched exactly. This is excluded from new findings. At 23,854 the distinct form Балтик keeps Baltik, as at 224 and 2,469.

Word counts include initials, Roman numerals and alphabetic fragments beside numbers, including copied URL fragments at 23,774. Numbers and punctuation alone are excluded. Internal hyphens and apostrophes remain inside words. All words and intervening separators aligned. There were no conversion-side additions, omissions, splits or joins. The split at 22,997 (xa lıqlarınıñ) and the joins at 23,030 (Bolğayırawıl), 23,206 (RespublikasıAlekseyevsk) and 23,752 (ustavlarınaşulay) appear on both sides. At 23,757 two discretionary breaks inside вәкил­ләре and баш­корт are absent from wäkilläre and başqort. Both words are intact.

## Clear proposals

| Issue | Row | Proposal |
| --- | --- | --- |
| Clipped year modifier | 23,201 | елг → yılğ. Keep the missing final vowel absent. |
| Personal names | 23,362 and 23,401 | М.К. → M.K. and Габдерәзяковны → Ğabderäzyakovnı. The [election listing](https://alekseyevsk.ru/news/vybory-2025/v-alekseevskom-gorodskom-poselenii-podveli-itogi-vyborov) gives Кирамович. [Tatarica](https://tatarica.org/tat/razdely/istoriya/novejshee-vremya/personalii/bderzkov-gabdelhak-sfn-uly) identifies the chairman. |
| Village endings | 23,459 and 23,593 | Otarka and Sabaqayka. Both endings are part of the name. The dative remains -qa for the recipients at 23,743 and 23,860. |
| Stem consonant | 23,472 | хакыйкәтлеген → xaqıyqätlegen. §20 permits q before ä. Compare §39’s хакыйкый and 23,925’s Хакыйкатьтә. |
| Russian title | 23,856 | Only the first лингвокультурология takes lingvokulʼturologiya. The [catalogue](https://nb.nlr.ru/opac-detail.pl?biblionumber=20903&shelfbrowse_itemnumber=6120101) and и establish Russian wording. The Tatar use after хезмәтендә keeps -iä. |
| Mixed script | 23,945 | Kpeдит → Kredit. The same list includes Кредит. Keep the source glyphs. |

## Matters for review

- Seven occurrences of һәлак share one question from batches 21–23. Lean toward retaining hälaq pending clarification of §39(b) and [the Academy examples](../../../tests/antat_gold_reference_cases.py#L9362). Compare the actual spelling һәләк → häläk at 23,170 and the longer noun һәлакәтне → hälakätne at 23,987.
- Other readings concern Губеева, Озеровның, Галлямов, балаган, рундук, the initial in Г.Р. Рәхимова and КАСУМОВның. The initial correction at 23,362 is independent of the family name. At 23,935 the office and surname suggest a comparison, but the personal names differ. Do not infer the identity.
- Four source questions concern a misleading ц environment in Федерциясе, apparent softness in суммаларь, a quote replacing the opening vowel of өлкәсенең, and гь in турындагь. The [source policy](../../../DATASET_CARD.md#script-confusion-and-source-repairs) supports retaining straightforward printed noise. At 23,695 and 23,762, ж and җ remain j and c. At 23,693 the printed әшләре and өш are both accounted for.
- Context supports different spellings for Соловьевка and Васильевка as village names (23,094 and 23,260) versus surname datives (11,502 and 24,098). At 23,824 the common noun in Комсомолец-агитаторның takes s, while the newspaper at 23,368 keeps ts. At 23,970 Живков places Болгария in Europe, unlike the historical work at 1,301.
- Retain Ğ for [Ғәлимов Сәләм](https://kitap.bashkort.org/storage/files/%D0%95%D0%93%D0%95%D0%A0%D0%9C%D0%95%D0%9D%D0%A1%D0%95%20%D0%91%D0%AB%D0%A3%D0%90%D0%A2%20%D0%91%D0%90%D0%A8%D2%A0%D0%9E%D0%A0%D0%A2%20%D3%98%D2%98%D3%98%D0%91%D0%98%D3%98%D0%A2%D0%95.pdf#page=180) at 23,385 and [Гази Кашшаф](https://tatarica.org/tat/razdely/kultura/literatura/shheslr/kashshaf-gazi-soltan-uly) at 23,611. [Екатерина Константиновна](https://pravo.tatarstan.ru/file/npa/2019-01/322196/npa_322197.pdf#page=22) supports Y.K. at 23,767. [Чёртово](https://tatarica.org/ru/razdely/municipalnye-obrazovaniya/municipalnye-rajony/pestrechinskij-rajon-1/chyortovo) supports Çortovo at 23,889 under §36 and the dataset extension to ч.

[Checkpoint](checkpoint.json) · Batch 25 starts at **23,994**, sent_024461. There are 5,522 pairs left. Hold review until batch 25 is complete. Repeat the [near-duplicate check](../near-duplicates-after-15/README.md) once the entire scan is complete.

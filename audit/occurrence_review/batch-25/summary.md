# Batch 25 · fifth of five before review

Rows **23,994–24,993** cover sent_024461 through sent_025464 in the [unchanged snapshot](inputs.json). The export contains 29,515 pairs in ascending stable ID order after exact-pair deduplication. No corrections have been applied.

| Measure | Result |
| --- | ---: |
| Complete pairs | 1,000 |
| Word occurrences assessed per side | 40,133 |
| Internal hyphen boundaries | 448 |
| Clear correction occurrences | 6 in 6 pairs |
| Reading questions | 8 in 8 pairs |
| Possible source repairs | 6 in 5 pairs |
| All judgment occurrences | 14 in 13 pairs |
| Pairs with findings | 19 |
| Unresolved alignment questions | 0 |

[Coverage](coverage.tsv) gives one contextual note per pair and the positions of all findings. [Findings](findings.tsv) gives both contexts, stable IDs, one-based word numbers, zero-based character offsets, evidence and reasons. [Comparisons](comparisons.tsv) records ten related occurrences outside the batch. They contribute no extra coverage or findings. [Checkpoint](checkpoint.json) · [Five-batch review](../review-21-25/README.md)

## Coverage checks

The [read-only SQLite comparison](preflight.json) matched all 1,000 IDs, source texts and resolved targets using the manifest choices. The [pending Baltic changes](../repeat-16-20/Baltic-applied.json) affect none here. Mechanical checks covered each pair’s word sequence and separators. Contextual review followed export order. A second comparison checked exact forms, components, related stems, alternate written vowels, initials, loans and names against the full export.

Initials, Roman numerals, letter fragments and alphabetic suffixes beside numbers count as words. Numbers and punctuation are excluded. Hyphenated words count once with each component checked separately. No lexical additions, omissions, splits or joins were introduced by conversion. At 24,280 the internal soft hyphen in ту­рында disappears in turında. The source breaks in максат- ны, арасын- дагы and институт- ларны at 24,546 remain visible. At 24,595 Федера- циясендә gives Federa- tsiäsendä with the same break and the intervocalic ts of the entire stem. At 24,972 КУП ләр and ГМЧ да keep their spacing.

## Clear proposals

| Row | Printed form | Current | Proposed | Basis |
| ---: | --- | --- | --- | --- |
| 24,006 | Р | R | P | Price paired with Q for quantity in a formula. Preserve both indices. |
| 24,119 | Justicестиция | Justicyestitsiä | Юстиция → Yustitsiä | Restore the ministry name on both sides, as at 24,108. |
| 24,137 | P. Батулла | P. Batulla | Р. Батулла → R. Batulla | The playwright is [Рабит Батулла](https://tatarica.org/tat/razdely/kultura/literatura/shheslr/batulla-rabit). Restore the initial on both sides. |
| 24,584 | Мәсәгүт | Mäsägüt | Mäsäğüt | The [Aznaqay locality](https://tatarica.org/tat/razdely/municipalnye-obrazovaniya/municipalnye-rajony/aznakaj-rajony/msgut) recurs at 28,752. Preserve both ә and the final ү. |
| 24,714 | rасырларга | rasırlarğa | гасырларга → ğasırlarğa | Restore the century noun after XIII-XIV on both sides. |
| 24,816 | Семга | Semga | Syomga | The [village entry](https://tatarica.org/ru/razdely/municipalnye-obrazovaniya/municipalnye-rajony/kamsko-ustinskij-rajon-1/bolshaya-yangasala) explicitly gives Сёмга. Apply §33 and the card’s omitted-ё decision. |

## Matters for discussion

- The tariff symbol С at 24,113 could designate either the letter of a term or the shape of an indexed variable. Compare the price formula at 24,006.
- At 24,166, compare ТТОКИТК with **т**өзелеше **т**әмамланган **о**бъектларны **к**абул **и**тү **т**әртибенә **к**үзәтчелек at 14,767 and the wording at 24,690. This suggests TTOQİTK from qabul and küzätçelek under the [initialism decision](../../../DATASET_CARD.md#L366). Reopen [the provisional decision](../review-11-15/judgment.md#L294) for sent_011609, now at 11,228. The formal expansion still needs confirmation.
- Keep Енабердино with 21,895, the two unexpanded initials at 24,172 and 24,697 provisional, and Гайнулла at 24,771 with 2,359 and 7,069. All three of the latter use Ğäynulla while the surname family uses Ğaynullin. Evidence for the personal name does not establish a uniform pronunciation.
- At 24,405 and 24,424, discuss hälaq together with the other instances in this cycle. Compare printed һәләк at 23,170 and the noun family hälakät at 24,383, 24,708 and 24,928.
- The six source questions cover clipped егә at 24,290, both words of җиңүе алмачягы at 24,304, өшләре at 24,857, Жирле at 24,975 and акглар at 24,980. The parallel at 20,093 supports considering the two words together, including at 609. The last three questions concern duplicated terminology with competing forms. The printed letters themselves are accounted for. Retain ordinary faithful noise, including ж and җ alternations such as 24,895, absent a concrete training concern.

## Context checks supporting retention

- Васильевка at 24,098 addresses a person and takes -qa. Андреевка appears twice as a village at 24,843 with -ka, unlike the personal dative at 10,864. Яңасала at 24,816 has explicit ң, unlike Янгасала at 20,956.
- The service centre at 24,483 uses KFÜ and KFU. The university at 24,173 uses QFU. Милосердие at 24,868 belongs to the [bilingual association](../repeat-16-20/index.md#L258). The Russian title at 24,561 has Rossiya. The legal wording at 24,669 takes Uçrejdenie in Tatar.
- At 24,345 compare [Абзалова](https://tatarica.org/application/files/8516/8509/8937/Sabirzyanov_Istoriya_tatarskoj_ehnciklopedii.pdf#page=74) and [Шәйдуллин](https://nlr.ru/res/epubl/rue/articles/ve3.pdf#page=163). At 24,608 [Гомәр Исмәгыйль улы](https://prav.tatarstan.ru/tat/usmanov-gumer-ismagilovich.htm) supports Ğ. At 24,865 the [district listing](https://pravo.tatarstan.ru/file/npa/2016-01/17341/npa_17342.pdf#page=8) and [full name](https://www.lawmix.ru/zakonodatelstvo/1517301_10?page=2) identify the same official as at 20,393. Both Tatar notices use W. Y.
- The [village head](https://ru.wikipedia.org/wiki/Старочекалдинское_сельское_поселение) at 24,163 has a dotted parallel for Korolyov. The [Laishevo appointment](https://pravo.tatarstan.ru/file/npa/2024-08/1452092/npa_1452093.pdf) at 24,716 supports retaining written e in Fedorina pending stronger evidence. At 24,510 the [sports listing](https://storage.minsport.gov.ru/cms-uploads/cms/Byulleten_12_161bc88cc2.pdf#page=23) also uses е in Сурмачевский.
- The named prime minister at 24,307 receives Xalikov. Compare the [surname decision](../review-6-10/judgment.md#L18) and the explicit Халикъ улы at 17,625. At 24,938 Qamil refers to the mufti, unlike the Indian poet at 163. At 24,916 körän describes a phrase, unlike the scriptural name at 4,283.

Pause for discussion. The next unreviewed pair starts at row 24,994, sent_025465. There are 4,522 pairs left on this snapshot.

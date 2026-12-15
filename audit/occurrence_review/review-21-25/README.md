# Batches 21–25 · release verified

All 208 queued findings have decisions. We changed 85, retained 122 and excluded one pair from training. Including comparisons and the deferred Baltic edits, the [135 substitutions](C01-S03-substitutions.tsv) changed 119 pairs. Of these, 101 changed only in Latin and 18 in both scripts.

The [verified release](C01-S03-release.json) contains 29,514 pairs. All 29,395 other retained pairs matched the previous export byte for byte. Every character outside the approved spans in the 119 changed pairs also matched. Only row 20,564 (`sent_021013`) was removed. All later rows moved up one position. The review records below retain their original row numbers and describe the state before regeneration.

The five batches cover 5,000 consecutive pairs, sent_020440 through sent_025464, in the [recorded export](../batch-25/inputs.json). The [review queue](queue.tsv) has one entry for each finding, including the original word positions, source and target context, and references. Counts and spellings below reflect the original scan. A proposal that restores Cyrillic text requires separate consideration of both sides.

| Batch | Export rows | Words per side | Internal hyphens | Clear | Reading questions | Source questions | Affected pairs |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [21](../batch-21/summary.md) | 19,994–20,993 | 40,421 | 468 | 10 | 12 | 91 | 81 |
| [22](../batch-22/summary.md) | 20,994–21,993 | 40,706 | 423 | 14 | 11 | 1 | 25 |
| [23](../batch-23/summary.md) | 21,994–22,993 | 40,211 | 440 | 12 | 9 | 2 | 19 |
| [24](../batch-24/summary.md) | 22,994–23,993 | 40,136 | 374 | 8 | 14 | 4 | 24 |
| [25](../batch-25/summary.md) | 23,994–24,993 | 40,133 | 448 | 6 | 8 | 6 | 19 |
| **Total** | **19,994–24,993** | **201,607** | **2,153** | **50** | **54** | **104** | **168** |

The scan identified 158 judgment occurrences and no unresolved alignments. Outside comparisons remain in the individual batch records. Overlapping sentence IDs are counted once in the last column. A finding spanning multiple words has a single anchor and a separate word_span. Batch 21 included 91 of the 104 source questions. All 104 were screened for concrete training risks before review.

At scan time the only differences from live SQLite were the [approved Baltic changes](../repeat-16-20/Baltic-applied.json) at 21,170 and 23,686. They are excluded from this queue.

Groups C01–C09 are applied. The 50 queued occurrences and 19 additional comparisons changed 63 pairs, including three source repairs. The export and manifest remain unchanged.

[J01a](J01a-retained.json) closed with all nine readings retained in seven sentences, including both initials in Ğ.Ğ. Yanturina. [J01b](J01b-retained.json) closed with all seven readings retained in four sentences. The comparison at row 13,864 also keeps G.R. Räximova.

[J02](J02-applied.json) closed with nine changes and eight retentions across [17 occurrences](J02-proposals.tsv). Row 23,362 now reads Ğallyamov M.K. in SQLite, combining the J02 surname and C01 initial. The export remains unchanged.

[J03](J03-applied.json) closed with 11 changes in nine sentences and 17 retentions across [28 occurrences](J03-proposals.tsv). All four spellings of Күләгәш now use k and g in SQLite, with vowels preserved as written. The export and manifest remain unchanged.

[J04](J04-retained.json) closed with all [thirteen occurrences](J04-proposals.tsv) retained in twelve sentences. For the next dataset-card update, record the approved departure from §39(b). Keep һәлак → hälaq and һәләк → häläk, with k in һәлакәт → hälakät and һәләкәт- → häläkät-. The [Academy examples](../../../tests/antat_gold_reference_cases.py#L9362-L9364) support the distinction. The [240 comparisons](J04-comparisons.tsv) in 212 pairs include the thirteen findings and do not advance coverage.

[J05](J05-applied.json) closed with five changes and one retention across [six occurrences](J05-proposals.tsv). Row 20,405 keeps Probujdenie. The two ТТОКИТК forms now read TTOQİTK, both detached енә endings read enä, and row 24,113 uses C 1. The export and manifest remain unchanged.

The [source review](source-screen.tsv) retained 80 of 104 findings because the visible letters and boundaries still have a defensible Latin reading. The other 24 questions are grouped below.

- [S01](S01-applied.json) closed with six paired spelling repairs and a matching abbreviation at row 537. All [seven pairs](S01-proposals.tsv) matched the expected changes after reopening SQLite. The export and manifest remain unchanged.
- [S02](S02-applied.json) closed with five paired repairs and three Latin readings of clipped Cyrillic openings. All [eight pairs](S02-proposals.tsv) matched after reopening SQLite, including the shifted review for ук and removal of the obsolete review for аналитиИГЫ. The export and manifest remain unchanged.
- [S03](S03-applied.json) closed with eight paired repairs in three sentences, the retained fragment ры → rı and one exclusion from training. The exclusion requires both the ID sent_021013 and its original source hash. The record remains in SQLite. The three repaired pairs matched the [approved changes](S03-proposals.tsv) exactly after reopening SQLite. The greeting and the construction clause rely on context and parallels. The original wording could not be verified.

## Review order

| Group | Subject | Occurrences | Distinct pairs |
| --- | --- | ---: | ---: |
| [C01](queue.tsv#L2-L6) | Personal initials | 5 | 5 |
| [C02](queue.tsv#L7-L12) | Given names and surnames | 6 | 6 |
| [C03](queue.tsv#L13-L18) | Omitted ё | 6 | 5 |
| [C04](queue.tsv#L19-L24) | Place names and dative endings | 6 | 6 |
| [C05](queue.tsv#L25-L30) | Stems, fragments and suffixes | 6 | 6 |
| [C06](queue.tsv#L31-L34) | Russian phrases and Tatar possessives | 4 | 4 |
| [C07](queue.tsv#L35-L38) | Abbreviations, identifiers and symbols | 4 | 4 |
| [C08](queue.tsv#L39-L43) | Mixed-script labels, names and initials | 5 | 5 |
| [C09](queue.tsv#L44-L51) | Damaged words and source repairs | 8 | 8 |
| [J01a](queue.tsv#L52-L60) | Initials in batches 21–22 | 9 | 7 |
| [J01b](queue.tsv#L61-L67) | Initials in batches 23–25 | 7 | 4 |
| [J02](queue.tsv#L68-L77) | Personal names | 10 | 10 |
| [J03](queue.tsv#L78-L88) | Places, borrowed words and omitted ё | 11 | 10 |
| [J04](queue.tsv#L89-L101) | The spelling of һәлак | 13 | 12 |
| [J05](queue.tsv#L102-L105) | Abbreviations, symbols and grammatical readings | 4 | 4 |
| [S](queue.tsv#L106-L209) | Possible source or boundary repairs | 104 | 74 |

## Clear proposals

Each link opens the original finding. The queue retains the full context and separate source and target spans. Where the proposed entry contains Cyrillic, the intermediate form is the proposed source repair.

### C01 · Personal initials

[Applied in SQLite](C01-applied.json) for all five entries and three matching initials at rows 9,999, 26,471 and 27,216. Export deferred.

| Row · word | ID | Source | Current | Proposal |
| --- | --- | --- | --- | --- |
| [20,011 · 9](../batch-21/findings.tsv#L3) | sent_020457 | Г | Ğ | G |
| [20,845 · 9](../batch-21/findings.tsv#L97) | sent_021295 | Г | Ğ | G |
| [21,265 · 8](../batch-22/findings.tsv#L9) | sent_021715 | Г | Ğ | G |
| [21,693 · 7](../batch-22/findings.tsv#L20) | sent_022144 | К | K | Q |
| [23,362 · 31](../batch-24/findings.tsv#L9) | sent_023824 | К | Q | K |

### C02 · Given names and surnames

[Applied in SQLite](C02-applied.json) for all six entries and [row 8,721](../batch-22/comparisons.tsv#L2). Added three occurrence-specific spelling approvals. Export deferred.

| Row · word | ID | Source | Current | Proposal |
| --- | --- | --- | --- | --- |
| [20,987 · 25](../batch-21/findings.tsv#L114) | sent_021437 | Бодряева | Bodryaeva | Bodryayeva |
| [21,577 · 12](../batch-22/findings.tsv#L17) | sent_022028 | Фәрвазетдинов | Färvazetdinov | Färwazetdinov |
| [21,868 · 15](../batch-22/findings.tsv#L24) | sent_022319 | Мәсгүт | Mäsgüt | Mäsğüt |
| [22,109 · 23](../batch-23/findings.tsv#L3) | sent_022564 | Бәһаветдинев | Bähavetdinev | Bähawetdinev |
| [22,898 · 14](../batch-23/findings.tsv#L22) | sent_023358 | Фәрвазетдинов | Färvazetdinov | Färwazetdinov |
| [23,401 · 13](../batch-24/findings.tsv#L10) | sent_023863 | Габдерәзяковны | Gabderäzyakovnı | Ğabderäzyakovnı |

### C03 · Omitted ё

[Applied in SQLite](C03-applied.json) for all 14 [proposals](C03-proposals.tsv) in 11 sentences, including the Kazan professor at row 3,392. Added matching occurrence-specific approvals. Export deferred.

| Row · word | ID | Source | Current | Proposal |
| --- | --- | --- | --- | --- |
| [20,810 · 31](../batch-21/findings.tsv#L94) | sent_021260 | Тюнев | Tyunev | Tyunyov |
| [21,198 · 32](../batch-22/findings.tsv#L6) | sent_021648 | Плетнева | Pletneva | Pletnyova |
| [22,273 · 2](../batch-23/findings.tsv#L8) | sent_022730 | Хеглунд | Xeglund | Xyoglund |
| [22,303 · 6](../batch-23/findings.tsv#L9) | sent_022761 | Левашево | Levaşevo | Levaşovo |
| [22,303 · 11](../batch-23/findings.tsv#L10) | sent_022761 | Левашево | Levaşevo | Levaşovo |
| [24,816 · 19](../batch-25/findings.tsv#L18) | sent_025287 | Семга | Semga | Syomga |

### C04 · Place names and dative endings

[Applied in SQLite](C04-applied.json) for all ten [proposals](C04-proposals.tsv), including four occurrences of Отарка at row 28,785, words 6, 15, 27 and 30. Added four occurrence-specific approvals. Export deferred.

| Row · word | ID | Source | Current | Proposal |
| --- | --- | --- | --- | --- |
| [21,807 · 31](../batch-22/findings.tsv#L22) | sent_022258 | Афганстанда | Afganstanda | Afğanstanda |
| [22,557 · 5](../batch-23/findings.tsv#L13) | sent_023016 | БОГОЛЮБОВКА | BOGOLYUBOVKA | BOGOLYUBOVQA |
| [22,968 · 3](../batch-23/findings.tsv#L24) | sent_023428 | Бранковка | Brankovka | Brankovqa |
| [23,459 · 6](../batch-24/findings.tsv#L11) | sent_023921 | Отарка | Otarqa | Otarka |
| [23,593 · 2](../batch-24/findings.tsv#L14) | sent_024055 | Сабакайка | Sabaqayqa | Sabaqayka |
| [24,584 · 9](../batch-25/findings.tsv#L14) | sent_025054 | Мәсәгүт | Mäsägüt | Mäsäğüt |

### C05 · Stems, fragments and suffixes

[Applied in SQLite](C05-applied.json) for all [six proposals](C05-proposals.tsv). Preserved the printed Cyrillic, including the clipped forms at 21,289 and 23,201. Added four occurrence-specific approvals. Export deferred.

| Row · word | ID | Source | Current | Proposal |
| --- | --- | --- | --- | --- |
| [21,289 · 24](../batch-22/findings.tsv#L10) | sent_021739 | Ка | Qa | Ka |
| [21,378 · 17](../batch-22/findings.tsv#L13) | sent_021828 | үзешчәнлеган | üzeşçänleğan | üzeşçänlegan |
| [21,691 · 11](../batch-22/findings.tsv#L19) | sent_022142 | ендәге | yendäge | endäge |
| [21,856 · 5](../batch-22/findings.tsv#L23) | sent_022307 | анализласак | analizlasak | analizlasaq |
| [23,201 · 5](../batch-24/findings.tsv#L6) | sent_023661 | елг | yılg | yılğ |
| [23,472 · 32](../batch-24/findings.tsv#L12) | sent_023934 | хакыйкәтлеген | xaqıykätlegen | xaqıyqätlegen |

### C06 · Russian phrases and Tatar possessives

[Applied in SQLite](C06-applied.json) for all [four proposals](C06-proposals.tsv). Preserved the printed б at 22,575 and changed only the Russian title at 23,856. The second occurrence in that sentence keeps the Tatar reading. Export deferred.

| Row · word | ID | Source | Current | Proposal |
| --- | --- | --- | --- | --- |
| [20,164 · 26](../batch-21/findings.tsv#L18) | sent_020611 | равновесие | ravnovesie | ravnovesiye |
| [21,018 · 21](../batch-22/findings.tsv#L2) | sent_021468 | кладовое | kladovoye | kladovoyı |
| [22,575 · 40](../batch-23/findings.tsv#L14) | sent_023034 | слебующие | slebuyuşçie | slebuyuşçiye |
| [23,856 · 6](../batch-24/findings.tsv#L22) | sent_024323 | лингвокультурология | lingvokulʼturologiä | lingvokulʼturologiya |

### C07 · Abbreviations, identifiers and symbols

[Applied](C07-applied.json) all [four proposals](C07-proposals.tsv) with three contextual reviews and a phrase-specific rule for the road standard. Both lookalike source letters stay as printed. Export deferred.

| Row · word | ID | Source | Current | Proposal |
| --- | --- | --- | --- | --- |
| [20,146 · 41](../batch-21/findings.tsv#L17) | sent_020593 | Ем | Yım | Yem |
| [21,553 · 24](../batch-22/findings.tsv#L16) | sent_022004 | P | P | R |
| [21,975 · 12](../batch-22/findings.tsv#L27) | sent_022428 | АУ | AW | AU |
| [24,006 · 1](../batch-25/findings.tsv#L2) | sent_024473 | Р | R | P |

### C08 · Mixed-script labels, names and initials

[Applied all five](C08-applied.json) as [reviewed](C08-proposals.tsv). Only 24,119 changed on both sides. At 24,137, the Latin P remains in the source and reads R in the target. Export deferred.

| Row · word | ID | Source | Current | Proposal |
| --- | --- | --- | --- | --- |
| [22,113 · 21](../batch-23/findings.tsv#L4) | sent_022568 | MMB | MMB | MMV |
| [22,394 · 30](../batch-23/findings.tsv#L12) | sent_022852 | ΤΠ | ΤΠ | TP |
| [22,915 · 42](../batch-23/findings.tsv#L23) | sent_023375 | Pap | Pap | Rar |
| [24,119 · 13](../batch-25/findings.tsv#L4) | sent_024586 | Justicестиция | Justicyestitsiä | Юстиция → Yustitsiä |
| [24,137 · 44](../batch-25/findings.tsv#L6) | sent_024605 | P | P | Р → R |

### C09 · Damaged words and source repairs

[Applied all eleven](C09-applied.json) as [reviewed](C09-proposals.tsv), including the matching occurrences at rows 26,872, 28,112 and 28,629. Only 20,458 and 24,714 changed on both sides. Export deferred.

| Row · word | ID | Source | Current | Proposal |
| --- | --- | --- | --- | --- |
| [20,045 · 27](../batch-21/findings.tsv#L9) | sent_020492 | күрсәткечләp | kürsätkeçläp | kürsätkeçlär |
| [20,458 · 1](../batch-21/findings.tsv#L42) | sent_020905 | колай | qolay | Николай → Nikolay |
| [20,605 · 30](../batch-21/findings.tsv#L60) | sent_021054 | карay | qaray | qaraw |
| [20,718 · 43](../batch-21/findings.tsv#L79) | sent_021167 | караy | qaray | qaraw |
| [21,672 · 10](../batch-22/findings.tsv#L18) | sent_022123 | apaсында | apasında | arasında |
| [22,216 · 45](../batch-23/findings.tsv#L7) | sent_022673 | Караp | Qarap | Qarar |
| [23,945 · 16](../batch-24/findings.tsv#L27) | sent_024412 | Kpeдит | Kpedit | Kredit |
| [24,714 · 8](../batch-25/findings.tsv#L16) | sent_025185 | rасырларга | rasırlarğa | гасырларга → ğasırlarğa |

[Resume checkpoint](../checkpoint.json) · The next unreviewed sentence is sent_025465 at row 24,993 in the verified release. There are 4,522 pairs left for full review.

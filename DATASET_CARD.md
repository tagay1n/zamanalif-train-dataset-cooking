---
pretty_name: Tatar Cyrillic to Zamanalif
license: mit
language:
  - tt
size_categories:
  - 10K<n<100K
tags:
  - transliteration
configs:
  - config_name: default
    data_files:
      - split: train
        path: data/training.jsonl
---

# Tatar Cyrillic to Zamanalif

This dataset contains **38,841 parallel sentence pairs** for converting written Tatar from Cyrillic to Zamanalif. The selection emphasizes words whose Latin spelling depends on context.

## Dataset structure

The release consists of one UTF-8 JSON Lines file, `training.jsonl`. The first 28,841 rows are the original collection. Rows 28,842–38,841 add 10,000 short texts in order from `sent_030001` to `sent_040000`. The file has no evaluation partition or split column. Each line contains three strings.

| Field | Description |
|---|---|
| `id` | Sentence identifier assigned during dataset construction |
| `cyrillic` | Curated source sentence in Cyrillic, including any embedded material kept from the source |
| `zamanalif` | Resolved Latin-script target |

This record shows the source spacing inside the parentheses and the Latin forms of four Tatar initialisms.

```json
{
  "id": "sent_011888",
  "cyrillic": "Дәрестә шәхескә кагылышлы универсаль уку гамәлләре (ШУУГ), регулятив универсаль уку гамәлләре (РУУГ ), танып белү универсаль уку гамәлләре (ТБУУГ), коммуникатив универсаль уку гамәлләре (КУУГ) кулланды.",
  "zamanalif": "Därestä şäxeskä qağılışlı universalʼ uqu ğamälläre (ŞUUĞ), regulyativ universalʼ uqu ğamälläre (RUUĞ ), tanıp belü universalʼ uqu ğamälläre (TBUUĞ), kommunikativ universalʼ uqu ğamälläre (KUUĞ) qullandı."
}
```

## Dataset creation

The source corpus contains Tatar text extracted from EPUB and PDF documents. Sampling favored context-sensitive letters and mixed-vowel words, filtered obvious extraction artifacts and limited the contribution of each document. [Upstream dataset](https://huggingface.co/datasets/yasalma/tt-structured-content)

Gemini supplied sentence and token annotations. Rules handled predictable forms. The original review resolved ambiguous spellings in context and shared them across compatible inflections. For the short extension, a model proposed conversions and an AI assistant reviewed each pair against the reference and the dataset policy. The maintainer adjudicated flagged groups. The extension has not had an independent human review of every pair. Export checks covered word alignment, spelling, capitalization, punctuation, spacing and digits.

Of the short texts, 2,000 were selected with 1–3 words, 2,500 with 4–6, 2,500 with 7–10, 2,000 with 11–15 and 1,000 with 16–20. The selection included 7,000 difficult and 3,000 everyday examples. Final periods were deliberately removed from 1,483 examples in both scripts. Some texts are headings or fragments of dialogue.

The word-by-word review covered **39,522 distinct sentence IDs** and **1,280,211 source word occurrences** across successive releases. The counts reflect the text at review time. We counted the repeat review of batches 16–20 once.

| Review | Sentence pairs | Source word occurrences |
|---|---:|---:|
| [Batches 1–5](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/batches-1-5.md) | 5,000 | 207,801 |
| [Batches 6–10](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/batches-6-10.md) | 5,000 | 202,933 |
| [Batches 11–15](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/batches-11-15.md) | 5,000 | 203,163 |
| [Batches 16–20](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/README.md) | 5,000 | 201,764 |
| [Batches 21–25](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/README.md) | 5,000 | 201,607 |
| [Batches 26–30](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/README.md) | 4,522 | 182,499 |
| [Short extension, batches 1–10](audit/short-v1/decisions.md) | 10,000 | 80,444 |

All **38,841 released pairs** have had a word-by-word review. Of the 29,522 IDs in the original review, four were excluded for mixed or interleaved passages, five became exact repeats after corrections and 672 were omitted as reviewed variants of other records. The review counts above include these IDs. [Coverage](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/coverage-check.json) · [Release verification](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/C01-J08-release.json)

For near duplicates, the final review generally favored a noisier example when its target faithfully represented the printed source. For example, `sent_000154` keeps the break in `шөгыль- ләнде → şöğıl- lände`. We preserved distinct names, dates, grammatical readings and references such as `3.1` and `31`. The exporter checks specific IDs and texts before omitting a variant. [Selection policy and examples](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/near-duplicates-after-J08/auto-review.md)

## Privacy protection

We protected private details by replacing names, addresses, and contact details or generalizing identifying context. Replacement emails use `example.invalid`. Randomized phone and fax numbers may belong to others and should not be used.

## Conversion rules at a glance

Tatarstan’s law No. 2352 of 15 September 1999 gives the 34-letter Latin alphabet. The accompanying draft of 15 July 2000 gives the spelling rules. Section numbers below refer to the draft unless specified. [Reference PDF — Latin grafikası nigezendä tatar alfavitın torğızu turında](docs/Latin%20grafikas%C4%B1%20nigezend%C3%A4%20tatar%20alfavit%C4%B1n%20tor%C4%9F%C4%B1zu%20tur%C4%B1nda.pdf)

| Area | How it appears in the dataset |
|---|---|
| Basic letter correspondences | `ә → ä`, `ө → ö`, `ү → ü`, `җ → c`, `ң → ñ`, `һ → h`, `х → x`, `ж → j`, `ч → ç`, `ш → ş`, and `щ → şç`. Uppercase `И → İ` and `Ы → I` appear together in `ГИРЕВКАНЫ → GİREVKANI`. Two adjacent capital И give two dotted letters in `ВНИИДАД → VNİİDAD`. |
| Sound and context | `к`, `г`, and `в` can give `k/q`, `g/ğ`, and `v/w`, as in `күл → kül`, `кул → qul`, and `вак → waq`. Context also determines vowels and glides in words such as `егет → yeget`, `ел → yıl`, `ямь → yäm`, and `юл → yul`. |
| Stems and endings | The target usually keeps the stem reading through inflection and converts the Tatar suffix separately. Written `ый` stays `ıy`. Tatar usage generally has compact `ие → ie` and stem-final `ия → iä`. In a [Russian quotation or title](#russian-wording-inside-tatar-prose), distinguish `-ие → -iye`, `-ые → -ıye` and `-ия → -iya`. |
| Borrowed spellings | In adapted loans, `ц` generally becomes `s` at the start of a stem (`цирк → sirk`), at the end of a stem even before a vowel suffix (`абзацын → abzasın`), or after a consonant (`станция → stansiä`). Between vowels within the stem, `ц` generally becomes `ts` (`позиция → pozitsiä`). Names, initialisms, and compounds may follow different readings. A recognizable Russian `ё` can give `yo` even when the source prints `е`. A borrowed `в` keeps `v` inside a compound, as in `радио-телевидениедә → radio-televideniedä` (§§30, 86). |
| Apostrophes and layout | The modifier-letter apostrophe `ʼ` represents reviewed hamza or consonant softness. A separating sign can be represented by the glide alone. Source punctuation, spacing, digits, and case generally carry through. |

## Deliberate departures from the reference

| Case | Dataset decision |
|---|---|
| Written vowels | The draft gives `qäğäz`, `fiğel`, `şiğer` and `mäşğül`. We keep the printed vowels in `кәгазь → qäğaz`, `фигыль → fiğıl`, `шигырь → şiğır` and `мәшгуль → mäşğul`. The same choice gives `сәнгать → sänğat` (§81 prints `sänğät`). |
| The һәлак family | §39(b) proposes the harmonized form `häläk`. We use `һәләк → häläk` when printed with two front vowels, but keep `һәлак → hälaq` with final `q` after written `а`. The noun and its derivatives have `k`, as in `һәлакәт → hälakät` and `һәлакәтле → hälakätle`. [Academy examples](tests/antat_gold_reference_cases.py#L9362-L9364) · [Reviewed forms](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/J04-comparisons.tsv) |
| Soft signs | §80 prints `Kreml`. We keep final `ль` visible in `Кремль → Kremlʼ`. We use the glide alone in `статья → statya` (the law prints `stat’ya`) and `судья → sudya` (§35 marks softness after back vowels). |
| Names and places | §§19 and 84 use `Kamal` for Галиәсгар Камал. His surname and the theater named for him use the attested Tatar `Qamal`. We preserve the printed ending in `Томск → Tomsk` (§62 gives `Tomski`) and the recognizable `ts` in `Ямал-Ненец → Yamal-Nenets` (§80 gives `Nenes`). |
| Abbreviations | §89 gives `AlAZ` from the expanded name. We preserve the printed letters in `ЕлАЗ → YelAZ`. §67 prescribes a back-vowel suffix for initialisms. We retain the written front vowel in `ҮЯВдә → ÜYVdä`. |

We normally preserve printed word boundaries, hyphens and short-form punctuation. [Documented source repairs](#script-confusion-and-source-repairs) can change a boundary on both sides. For example, §91 gives `h.b.`, while the printed form `һ. б → h. b` keeps its space and missing final period. Page-level line breaking (§§92–98) is outside the scope of sentence pairs.

## Decisions the reference leaves open

| Case | How we chose the spelling |
|---|---|
| Two rules meet | §40 prints `mart(ta)` and `avgust(ta)`. We extend that doubling to other month endings, as in `марттан → marttan`. Ordinary loanwords follow §65 in `фактта → fakta`. |
| A stem has competing readings | We keep written vowels through inflection, as in `гамь → ğam` and `гамьсезлек → ğamsezlek`. The Academy also records `ğämsezlek`. For `музеен → muzeyen`, we carry the vowel of `музее → muzeye` into the accusative. |
| Meaning or language changes the reading | A field implement gives `маркерлар → markyorlar`, while coloured pens give `markerlar`. Tatar prose gives `Багряж авылы → Bağryaj awılı`. The Russian address gives `Багряж → Bagryaj`. |
| Missing sound or letter | We use a dotted parallel or an identified referent to recover omitted `ё`, as in `поселок → posyolok`. We mark hamza in reviewed stems with lexical or historical evidence, as in `сөаль → söʼal`. |
| Initials depend on the expansion | `КФУ → QFU` names the university in Kazan. `КФУ → KFU` names a multifunctional centre. When the source leaves an expansion uncertain, the index records the observed spelling, as in `КМР → QMR`. |

See [Contextual spelling decisions](#contextual-spelling-decisions) for examples where the same letters give different results. The audit registers identify individual occurrences. [Full-corpus audit](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/full_scan/README.md) · [Hyphen review](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/hyphen_components/README.md) · [Occurrence review, batches 1–5](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/README.md) · [Batches 6–10](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/README.md)

## Detailed conversion rules

### Written form and suffixes

<details>
<summary>Stem vowels, loanword endings and source punctuation</summary>

The target generally keeps source punctuation, whitespace, digits, and capitalization, including unusual joins such as `иде.Сөекле → ide.Söyekle` and internal hyphens such as `ок-тябрендәге → ok-täbrendäge`. Ordinary typos such as `коорупциягә → koorupsiägä` preserve realistic input noise. Clear artifacts that would teach an incorrect mapping were repaired or excluded. A printed break inside a word preserves its stem reading, as in `фи-дакарь → fi-dakär`. Syllables spoken separately in a breathing exercise give `ки-е-рен-ке-лек → ki-ye-ren-ke-lek`.

| Feature | Convention and examples |
|---|---|
| Separators and doubling | The data distinguishes `2нче → 2nçe`, `2-нче → 2-nçe`, and `2 нче → 2 nçe`. In the reviewed §65 forms, a Russian loan stem ends in two consonants and the Tatar suffix begins with the same consonant that ends the stem. The overlap is reduced in `съездда → syezda`, `поездда → poyezda`, and `факттагы → faktağı`. We extend §65 to borrowed names, as in `Ташкентта → Taşkenta` and `Фонтейнның → Fonteynıñ`. The printed stem also carries through in `пуктта → pukta`. The two lexical consonants of `металл → metall` carry through in `металллы → metallı`. Doubled `ц` has its own rule. |
| Month names with suffixes | We keep both consonants when a Tatar suffix starts with the consonant that ends a month name. §40 gives `mart(ta)` and `avgust(ta)`. We extend that spelling across suffixes as a calendar exception to §65, so each month keeps a consistent spelling in `мартта → martta`, `марттан → marttan`, `марттагы → marttağı`, and in `августта → avgustta`, `августтан → avgusttan`, `августтагы → avgusttağı`. The same boundary is visible in `июньнән → iyünnän`. |
| Written vowels and `й` | `ы` gives `ı` and `ый` gives `ıy`. The written vowel and the presence of `й` are retained in `музыка → muzıka`, `кагыйдә → qağıydä`, `шагыйрь → şağıyr`, `иҗтимагый → ictimağıy`, and `мөстәкыйльлек → möstäqıyllek` (§§33, 39, 75). Written mixed vowels carry through in `үзидарә → üzidarä`, `үзидәрә → üzidärä`, `сәламәт → sälamät`, and `гамәлгә → ğamälgä`. |
| Arabic and Persian adjective endings | §39(c) recommends harmonizing the suffix `-и` to `-ıy` after two back-vowel syllables, including `хайвани → xaywanıy`. We deliberately preserve the written ending. Printed `-и` gives `-i` and `-ый` gives `-ıy`, as in `ихтыяри → ixtıyari` and `ихтыярый → ixtıyarıy`. The distinction carries through inflection, as in `хайвани → xaywani` and `хайванидан → xaywanidan`. |
| Written `а` in `сәгать` and `сәнгать` | The guide prints `kilovatt-säğät` (§44) and `sänğät` (§81). We preserve the source’s second vowel throughout each family, including `киловатт-сәгать → kilovatt-säğat`, `сәгатькәчә → säğatkäçä`, and `декоратив-сәнгать → dekorativ-sänğat`. The written variant `сәгәт → säğät` keeps `ä`. |
| Months | Calendar stems follow §40, as in `апрель → aprel`, `июнь → iyün`, `июль → iyül`, `сентябрь → sentäbr`, `октябрь → oktäbr`, and `декабрь → dekäbr`. January follows §40 in `гыйнвар → ğinwar` and `гыйнварына → ğinwarına`. The dated variant `гинварында → ğinwarında` shares that reading. The shortened `гыйнврыннан → ğinwrınnan` preserves the missing `а`. The written `январ-` stem keeps `yanvar-`, as in `январь → yanvarʼ` and `январендагыча → yanvarendağıça`. Endings and separators carry through in `октябрендә → oktäbrendä` and `ноябрь-декабрь → noyäbr-dekäbr`. Names and Russian date forms keep their stems, as in `Октябрь урамы → Oktyabrʼ uramı` and `ноября → noyabrya`. |
| Tatar suffixes on borrowed stems | Borrowed stems keep their reading when a Tatar suffix is attached. In compounds, `социал-демократиянең → sotsial-demokratiäneñ` keeps the `k` of `demokrat-` (§84). In `уку-консультация → uqu-konsulʼtatsiä`, the Tatar component keeps the `q` of `uqu` (§20). Before `-ын`, `мониторингын → monitoringın` and `диалогын → dialogın` keep the final `g` of the borrowed stem. The Tatar suffix `-лык → -lıq` has `ğ` before a vowel ending, as in `агентлыгы → agentlığı` (§83) and `министрлыгының → ministrlığınıñ` (§20). The reviewed verbal and locative endings also keep `ğ` in `формалаштырганда → formalaştırğanda` and `пландагыдан → plandağıdan`. The reviewed loans ending in `k` or `g` take `-ka` under §58, as in `банкка → bankka`, `танкка → tankka`, and `диалогка → dialogka`. Other stems take `-qa` in `концертка → konsertqa` and `судка → sudqa`. The written dative `-га` gives `-ğa` in `метрга → metrğa`, `газга → gazğa`, and `МАУга → MAUğa`. Both reviewed occurrences of `конкурсантка → konkursantqa` use the Tatar dative of `konkursant`. Russian lexical `-ка` keeps `ka`, as in `заявка → zayavka`. The Tatar suffixes `-лау → -law`, `-лык → -lıq`, and `-ныкы → -nıqı` give `дәвалау → däwalaw`, `диспетчерлык → dispetçerlıq`, and `станокларныкыннан → stanoklarnıqınnan`. |

The ending in `объективка` depends on the sentence. A lens taking a dative gives `объективка → obyektivqa`. The document name `белешмә-объективка` retains Russian `-ka`. We reduce a repeated consonant under §65 only at an identified stem–suffix boundary. The printed `аргументт → argumentt` retains both consonants.

#### Consonants, glides, and established stems

The reviewed `гамь` family retains the written а in `гамь → ğam` and `гамьсезлек → ğamsezlek`. Sections 2 and 39 describe pronunciation and harmony in loans. The guide gives no example for this stem. The Academy dictionary records `ğämsez` and `ğämsezlek`. [Academy dictionary examples](tests/antat_gold_reference_cases.py#L1625)

The reviewed spellings carry the stem consonant through printed variants in `игтибар → iğtibar` and `мәгьнә → mäğnä`. The dataset uses `дуга → duga` for the arc or harness bow, including `дугасы → dugası`. The Academy dictionary gives `duğa` for the mathematical arc and `elektr duğası` for the electric arc. [Academy dictionary, ARC](https://suzlek.antat.ru/text.php?id=289076&sourname=30&kind=1)

- **Sound and origin.** Consonants follow the reading of the word (§§19–20, 30–31). Examples include `күл → kül`, `кул → qul`, `вак → waq`, and `вагон → vagon`. Written `къ` gives `q`, as in `тәкъдим → täqdim`. The Tatar color stems carry into `акгвардияче → aqgvardiäçe` and `кызылармеец → qızılarmeyes`. In the Nogai term `мунълау → muñlaw`, `нъ` represents the same nasal as `ң`. [Nogai grammar](https://minlang.iling-ran.ru/grammar/grammaticheskiy-ocherk-nogayskogo-yazyka)
- **Glides and written variants.** Distinguish `товар → tovar` and `тауар → tawar`. Keep `ү` and `в` visible in `әүвәл → äüwäl`, `мөрәүвәт → möräüwät`, and `мөнәүвәр → mönäüwär`. Write `әүс → äws`, as in `кәүсәдә → käwsädä` and `Фирдәүс → Firdäws`, while `Фирдәвес → Firdäwes` and `Фирдавус → Firdawus` reflect their written variants. Established readings give `Зәук → Zäwq`, `саксаул → saqsaul`, and historical `сауты → sawtı`. [Burbiel’s Tatar grammar](https://ibtrussia.org/sites/default/files/files/TTR_Gram_R_web.pdf) · [Study of Ğali Çoqrıy’s works](https://kpfu.ru/staff_files/F1414746606/Gali.Chokryj.mirasy.pdf) · [Comparative Turkic Lexicon, p. 68](https://altaica.ru/LIBRARY/turks/SIGTYA_Leksika.pdf#page=68)
- **Stems across inflections.** We generally preserve the vowels written in each Cyrillic stem. Restoring vowel harmony would require annotators to choose a pronunciation where the spelling alone leaves room for judgment. Preserving the written vowels also keeps variants such as `үзидарә → üzidarä` and `үзидәрә → üzidärä` distinct through inflection. The same policy gives `кәгазьләрдә → qäğazlärdä`, `фигыле → fiğıle`, `шигырьләр → şiğırlär`, and `мәшгульлек → mäşğullek`. The paper-word variants follow their own written vowels in `Қәгазь → Qäğaz`, `кагаз → qağaz`, and `кагәздә → qağäzdä`. Context can also distinguish stems. Burial mounds give `курганнар → qurğannar`. The agricultural term for a silage mound and the Russian city use the stem `kurgan-`. [Tatarstan Academy study, pp. 41–43](https://ft.antat.ru/uploads/185485693b167a3fec-%D0%A1%D0%B0%D1%84%D0%B0%D1%80%D0%BE%D0%B2_2.pdf#page=42) · [Agricultural handbook, p. 97](https://knc.ru/tatniva/wp-content/uploads/sites/5/2024/10/500-%D0%B0%D0%B3%D1%80%D0%BE%D1%81%D0%BE%D0%B2%D0%B5%D1%82%D0%BE%D0%B2-%D0%B8%D1%82%D0%BE%D0%B3.pdf#page=97)
- **Printed stems with `k`.** The guide spells four stems with `k` in `камзул → kamzul` (§§1, 19), `карават → karawat` (§41), `кораб → korab` (§10), and `якшәмбе → yäkşämbe` (§91). The ship noun keeps that consonant in `кораблар → korablar` and the printed variant `караблары → karabları`. Compare the verbal form `караб → qarab`. The verb in `планнар корабыз → plannar qorabız` keeps `q`.

Each part of a compound keeps its own reading. The Tatar road word gives `юл-төзелеш → yul-tözeleş`. Borrowed components keep their consonants and softness in `фитнес-акцияләр → fitnes-aksiälär` and `орден-медальләр → orden-medalʼlär`. In `участогын → uçastogın` and `механигын → mexanigın`, the written г belongs to the loan stem. The Tatar suffix in `министрлыгының → ministrlığınıñ` has ğ.

The wartime rank `фюрер → fyurer` follows §33’s Russian-loan reading of ю after a soft consonant. The three ranks listed together retain `fyurer` through the ending, as in `бригаден-фюрерларның → brigaden-fyurerlarnıñ`. In the Tatar word `юнь → yün`, the passage itself gives the pronunciation `йүн`.

</details>

### е, ё, ия, and я

<details>
<summary>Vowel readings, glides and omitted ё</summary>

#### е and ё

The verb “to cry” gives `елаучыны → yılawçını`. The stem of `егет → yeget` retains `ye` even after a hyphen in `иде-егеттә → ide-yegettä`. The Russian surname `Ярцева → Yartseva` takes `Ya`.

The initial glide of `Европа → Yevropa` also appears inside the reviewed compounds `һинд-европа → hind-yevropa` and `гомумевропа → ğomumyevropa`.

| Context | Convention and examples |
|---|---|
| Ordinary `е` and Russian `ё` | `е` gives `e`, `ye`, or `yı` according to the word, as in `белем → belem`, `егет → yeget`, and `ел → yıl`. Printed Russian `ё` gives `o` immediately after `ж`, `ч`, `ш`, or `щ`. §36 gives `щётка → şçotka`. The dataset extends this spelling to the other three consonants, as in `Биржёвка → Birjovka` and `отчёт → otçot`. Elsewhere a recognized `ё` reading gives `yo`, as in `шофёр → şofyor`, `актер → aktyor`, `заем → zayom`, and technical `приемник → priyomnik`. In `самые тяжелые минуты легкими → samıye tyajolıye minutı lyogkimi`, the Russian adjectives `тяжёлые` and `лёгкими` are both printed with `е`. |
| Russian `актёр` (“actor”) | The reading `aktyor` carries through Tatar endings and derivatives. Both `актерлары` and `актёрлары` give `aktyorları`, and `актерлык` gives `aktyorlıq`. |
| Russian `контролёр` (“inspector”) | The stem in `контролер → kontrolyor` carries through Tatar endings, as in `контролердан → kontrolyordan` and `контролерларына → kontrolyorlarına`. In `sent_030326`, the technical phrase `йозак контролеры → yozaq kontrolerı` has a provisional reading. The context is unclear. |
| Russian `призёр` (“prizewinner”) | In competition results, `призер` gives `prizyor`. The same stem appears in `бронза призеры → bronza prizyorı` and `призерларына → prizyorlarına`. |
| Russian `путёвка` (“voucher” or “referral”) | The plural `путевкалар → putyovkalar` and the possessive `путевкасы → putyovkası` keep the stem in `путевка → putyovka`. |
| Russian `лётчик` and `переплётчик` | References to pilots give `летчик → lyotçik` and `летчикларга → lyotçiklarğa`. Lists of printing workers give `переплетчиклар → pereplyotçiklar` (“bookbinders”). |
| Russian `чертёж` (“technical drawing”) | Tatar endings attach to `çertyoj`, as in `чертежлар → çertyojlar`, `чертежларның → çertyojlarnıñ`, and `чертежлы → çertyojlı`. |
| Possessive `е` across inflections | The `yı` in §80’s `крае → krayı` carries through `краенда → krayında` and `краеның → krayınıñ`. The same pattern gives `строеның → stroyınıñ` for the social order and `маена → mayına` in references to both May and oil. |
| Possessive vowel in `музей` | Both `muzeyen` and `muzeyın` appear in Latin-script accounts of opening a museum. The dataset carries the vowel of `музее → muzeye` through `музеен → muzeyen` and `музеена → muzeyena`. The distinct written form in `көтепханә-музейы` keeps `музейы → muzeyı`. [Speak.Tatar, `muzeyen açtık`](https://speak.tatar/tt/lit/tat/text/janga-uyilgan-uylar-10/?a=latin) · [Azatlıq, `muzeyın açu`](https://www.azatliq.org/a/743299.html) |
| Russian plural and neuter endings | The adjective in `крепостное право` gives `крепостное → krepostnoye`. The Russian title `Вожатые 2.0` gives `Vojatıye 2.0`. In `пионер вожатые` followed by one leader’s name, the Tatar possessive gives `vojatıyı`. |
| Omitted `ё` in reviewed loans and names | The same vowel carries through Tatar endings in `пленка → plyonka` and `пленкаларны → plyonkalarnı`. Printed `Гёте → Gyote` supports `Гете → Gyote` and `Гетенең → Gyoteneñ` for the writer. In `Академик Королев урамы`, the academician’s surname gives `Korolyov`. Other people printed as `Королев` require evidence for their own reading. |
| Russian `гимнастёрка` (“military tunic”) | The noun gives `гимнастерка → gimnastyorka`. The Tatar adjective for someone wearing the tunic keeps the same stem in `гимнастеркалы → gimnastyorkalı`. |
| Russian `ларёк` (“kiosk”) | Both `лареклар` and `ларёклар` give `laryoklar`. The same stem appears in `ларекны → laryoknı` and `лареклардагы → laryoklardağı`. |
| Russian `козырёк` (“canopy”) | In descriptions of building entrances, `козырек` gives `kozıryok`. The same stem appears in `козырекларны → kozıryoklarnı` and `козырекларын → kozıryokların`. |
| Russian `казённый` | The adjective gives `казенный → kazyonnıy`. Two parallel passages preserve their printed endings in `казенно-либераль → kazyonno-liberalʼ` and `казенный-либераль → kazyonnıy-liberalʼ`. |
| Russian pronouns in quotations | In the two passages beginning `Все это было бы смешно`, neuter `всё` gives `Все → Vsyo`. Plural `все` gives `vse` in `Пока все дома`. In `словно бы ее ничего не касалось`, the pronoun `её` (“her”) gives `ее → yeyo`. |
| Place name `Орёл` | Both the regional capital and the Laishevo District village give `Орел → Oryol`. The Tatar dative gives `Орелга → Oryolğa` and the ablative gives `Орелдан → Oryoldan`. |
| Place name `Кишинёв` | The city gives `Кишинев → Kişinyov`, including `Яссы-Кишинев → Yassı-Kişinyov`. The district adjective has the same stem in `Кишиневский → Kişinyovskiy`. |
| Names with `Берёзов-` | The city name gives `Березовскийдан → Beryozovskiydan` and the company name «Березовские зори» gives `Березовские → Beryozovskiye` because the Russian adjective agrees with the plural noun. The village name keeps its stem in `Березовканы → Beryozovkanı`. |
| Russian `молодёжь` (“youth”) | The noun and adjective share `molodyoj`, as in `молодежи → molodyoji` and the street name `Молодежная → Molodyojnaya`. The mixed-script event name gives `PROмолодежь → PROmolodyoj`. |
| Russian adjective `зелёный` (“green”) | Street and settlement names give `Зеленая → Zelyonaya`, and the newspaper title gives `Зеленый Дол → Zelyonıy Dol`. In the title `Опадают зеленые листья`, the plural adjective gives `зеленые → zelyonıye`. The split street name gives `Зе-леная → Ze-lyonaya`. The participles have `ё` after `н`, as in `Озелененные → Ozelenyonnıye` and `озелененных → ozelenyonnıx`. |
| Russian `партнёр` (“partner”) | The noun and its Tatar derivatives share `partnyor`. Both `партнерлык` and `партнёрлык` give `partnyorlıq` (“partnership”), and the possessive form `партнерлыгы` gives `partnyorlığı`. |
| Russian `волонтёр` (“volunteer”) | The common noun keeps `volontyor` in Tatar forms such as `волонтерлар → volontyorlar` and `волонтерлык → volontyorlıq`. In the same passage, `Волонтер-экологлар → Volontyor-ekologlar` and `волонтёр-медиклар → volontyor-mediklar` share that reading. |
| Russian surnames Пугачёв and Чебышёв | The historical names give `Пугачев → Pugaçov` and `Чебышев → Çebışov`. The Tatar genitive `Пугачевның → Pugaçovnıñ` and the Russian genitive `Пугачева → Pugaçova` share the same stem. |
| Russian surname Хрущёв | Both `Хрущев` and `Хрущёв` give `Xruşçov`. The surname takes the Tatar dative in `Хрущевка → Xruşçovqa`. The housing term keeps its Russian ending in `хрущевка → xruşçovka`. |
| Russian `счёт` (“account” or “count”) | The noun and its derivatives use `sçot`, as in `счетларына → sçotlarına`, `счетчиклар → sçotçiklar`, and `субсчетка → subsçotqa`. Both `счеттагы` and `счёттагы` give `sçottağı`. |
| Russian `расчёт` (“calculation” or “settlement”) | Both `расчетларны` and `расчётларны` give `rasçotlarnı`. The compound `хозрасчет` gives `xozrasçot`. In the Russian plural adjective `расчетные → rasçotnıye`, the ending `-ые` gives `-ıye`. |
| Russian `учёт` (“accounting” or “registration”) | In the bookkeeping passages, both `учеты` and `учёты` give `uçotı`. The same stem appears in the dative `учетка → uçotqa`, the derivative `учетчик → uçotçik`, and the joined source form `паспортаучетлы → pasportauçotlı`. |
| Russian `зачёт` | Academic assessments and financial offsets both use the stem `zaçot`. Parallel passages give `зачет-ларга → zaçot-larğa` and `зачетларга → zaçotlarğa`. In `Зачетка яки имтиханга`, the Tatar dative gives `Зачетка → Zaçotqa`. |
| Russian `почёт` (“honour”) | Both `почетлы` and `почётлы` give `poçotlı`. The same stem appears in awards and titles, as in `Почет → Poçot` and `почетный → poçotnıy`. |
| Russian `отчёт` (“report”) | Both `отчет` and `отчёт` give `otçot`. The same reading carries through `отчетларын → otçotların` and `отчетка → otçotqa`. |
| Russian `шахтёр` (“miner”) | In lists of occupations, both `шахтерлар` and `шахтёрлар` give `şaxtyorlar`. The same reading carries through `шахтерларның → şaxtyorlarnıñ` and `шахтерларыннан → şaxtyorlarınnan`. |
| Russian `-жёр` in loans | In the reviewed passages, the source prints `е` for `ё` after `ж`. The reading `дирижер → dirijor` carries through `дирижеры → dirijorı` and `дирижерлык → dirijorlıq`. The same `жё → jo` reading gives `стажерның → stajornıñ` (“of the trainee”) and `тренажерлар → trenajorlar` (“training devices”). |
| Russian `режиссёр` (“director”) | Both `режиссер` and `режиссёр` give `rejissyor`. Inflections and compounds keep the same stem, as in `режиссерлары → rejissyorları` and `кинорежиссер → kinorejissyor`. The related noun `режиссура` gives `rejissura`. |
| §33 `шофёр` (“driver”) | Both `шофер` and `шофёр` give `şofyor`. Inflected forms keep the same stem, as in `шоферларга → şofyorlarğa` and `шофёрны → şofyornı`. |
| §33 `самолёт` and `пулемёт` | The stems keep `yo` when the source prints `е` for `ё`, including in `самолетлар → samolyotlar` and `пулеметчик → pulemyotçik`. The same reading of `-мёт` gives `миномет → minomyot`, `минометчик → minomyotçik`, and `минометчыларга → minomyotçılarğa`. |
| Russian `посёлок` (“settlement”) | Both `поселок` and `посёлок` give `posyolok`. The same reading carries through Tatar endings, as in `поселокларда → posyoloklarda`. Where the source writes `г`, the target uses `g`, as in `поселогын → posyologın` and `посёлогында → posyologında`. The Актүбә passage in `sent_016953` has the variant `поселыгында → posyolıgında`, retaining the written `ы` after `л`. |
| `ие` in Tatar and Russian | The usual reading is compact `ie` (§33), as in `тиеш → tieş`, `заданиегә → zadaniegä`, and `Вәлиевнең → Wälievneñ`. A Russian loan used as a Tatar word keeps compact `ie`, as in `учреждение хезмәткәрләре → uçrejdenie xezmätkärläre`. Written `й` stays visible in `бийер → biyer`. In a clearly Russian citation, the glide appears in nouns such as `проявление → proyavleniye`, `описанием → opisaniyem` and `развитие → razvitiye`, as well as adjectives such as `Татарские → Tatarskiye`. See [how to identify the language of a phrase](#russian-wording-inside-tatar-prose). |
| `е` after a vowel | Stems without a glide use plain `e`, as in `проект → proekt`, `проекция → proeksiä`, and `траекториясен → traektoriäsen`. A separate glide stays visible in `проектируемых → proektiruyemıx` and `поезд → poyezd`. [Russian Language Institute, §3](https://oross.ruslang.ru/paragraph/3) |

Two occurrences of `маркерлар` have different readings. A list of sowing implements gives `markyorlar`, from agricultural `маркёр`. A list of art supplies gives `markerlar` for coloured pens. The field-marking verb shares the agricultural stem in `маркерлау → markyorlaw`. In `сыек веретенной май`, the reviewed adjective keeps the written vowel in `веретенной → veretennoy`. District names likewise identify the settlements in `Репьевка → Repyovka` and `Чертово → Çortovo`. [Agricultural term](https://gramota.ru/biblioteka/spravochniki/slovar-trudnostey/marker-i-marker) · [Репьёвка](https://tatarica.org/tat/razdely/municipalnye-obrazovaniya/municipalnye-rajony/kajbickij-rajon-1/repyovka) · [Чёртово](https://tatarica.org/tat/razdely/municipalnye-obrazovaniya/municipalnye-rajony/pestrechinskij-rajon-1/chyortovo)

In the road-safety report, the original newspaper prints `Алёна Александровна`, supporting `Алена → Alyona` for this speaker. Other people named `Алена` retain the written vowel where the reading is uncertain. The farm name `Шахтер → Şaxtyor` shares its stem with `шахтёр → şaxtyor`. [Interview with the inspector](https://bugulma-tatarstan.ru/news/news/sotrudnik-otdeleniia-gosavtoinspekcii-omvd-rossii-po-bugulminskomu-raionu-rasskazala-o-professii) · [Local account of the farm name](https://atnya-rt.ru/news/khbrlr/komyrgua-namazy)

#### ия at stem endings and within stems

| Context | Convention and examples |
|---|---|
| End of a stem in Tatar usage | Stem-final `ия` generally gives `iä` (§33), including in loans, country names, and before Tatar suffixes. Examples are `Россия → Rossiä`, `академиясе → akademiäse`, `орфография → orfografiä`, and `әүлияләрнең → äwliälärneñ`. A written `й` stays visible in `әүлийә → äwliyä`. |
| Clear Russian usage | Russian phrases, titles, glosses, and identifiable Russian endings use `iya`, as in `сельского поселения → selʼskogo poseleniya`, `бүлмәләр (помещения) → bülmälär (pomeşçeniya)`, and `преданиям → predaniyam`. The Tatar default applies in ambiguous or mixed context, as in `Поселения буенча → Poseleniä buyınça`. |
| Within a stem | The reading of the stem carries through inflection. Sections 33 and 39 give both compact `ияк → iäk` and `әдәбият → ädäbiyat`. Other compact stems include `нәшрият → näşriät`, `мәдәният → mädäniät`, and `предприятие → predpriätie`. Compact `ia` keeps back `a` in `мияу-мияу → miaw-miaw`, `бадиян → badian`, and `Һәфтияк → Häftiak`. |
| Audible glide within a stem | The Russian glide and back vowel give `iya` in `макияж → makiyaj`, `Свияжски → Sviyajski`, and `приямкалар → priyamkalar`. The animal name in §78 gives `мияубикә → miyawbikä` in lowercase word lists. The Arabic quotation `биядик → biyadik` also has a consonantal `y`. [Russian Language Institute, §3](https://oross.ruslang.ru/paragraph/3) |

Russian sequences preserve both `я → ya` and `й → y`, including repeated `y` in `Крайняя → Kraynyaya` and `гуляй → gulyay`.

A stem keeps its `ya` or `yä` through inflection. The suffix follows its own written vowel. Thus `идея → ideya` gives `идеяләр → ideyalär`, and `өяз → öyäz` gives `өязендәге → öyäzendäge`. The draft gives `хыянәт → xıyänät` (§32), which carries into `хыянәтчеләрнең → xıyänätçelärneñ`. The same principle gives `ямь → yäm` and `ямьсез → yämsez`, or `ящик → yaşçik` and `ящиклар → yaşçiklar`.

The stem vowel also stays when the written `ь` drops before a vowel, as in `җинаять → cinayät` and `җинаятенә → cinayätenä`. The spelling variants `вазгыять → wazğıyät` and `вәзгыять → wäzğıyät` share `yä` and preserve their written first vowels.

A Russian loan stem can keep `ya` before a front-vowel Tatar suffix, as in `статья → statya` and `статьяләренә → statyalärenä`, or `крестьян → krestyan` and `крестьяненең → krestyaneneñ`.

#### я in Arabic and Persian loans

The dataset follows the printed spelling in §39(a) for `кыямәт → qiämät`, including `Кыямәткә → Qiämätkä`. For `киная` in the sense “allusion”, the Academy dictionary gives `kinayä` and `кинаяләп → kinayäläp`. Inflected forms retain that stem, as in `кинаяләр → kinayälär`. [Academy dictionary entries for ALLUDE and ALLUSION](tests/antat_gold_reference_cases.py#L3217)

A front vowel without a glide in the Tatar reading gives `ä`. The draft gives general sound-based guidance (§§2, 20, 33, 39). Actual readings vary by family, as in `инкяр → inqär` and `сәяхәт → säyäxät`. Both `kä` and `qä` occur, depending on the consonant. The rest of the stem and its endings stay visible.

| Pattern | Corpus examples |
|---|---|
| `кя → qä` | `кяфер → qäfer`, `кяферлек → qäferlek`, `әфкярыны → äfqärını`, `кярханәләрен → qärxanälären`, `маликянә → maliqänä`, `имкян → imqän`, `никях → niqäx`, `Закятның → Zaqätnıñ`, `зәкятне → zäqätne`, `кямил → qämil`, `кяһин → qähin`, `кяшки → qäşki`. The variant `кәфер → käfer` has its own stem. |
| `кя → kä` | `кяне → käne`, `мәкян → mäkän`, `кятиб → kätib`, `сәркятиб → särkätib`, `Микяил → Mikäil`, `шөрәкясе → şöräkäse`. The reviewed `-кяр`, `-кәр`, and `-карь` variants share `-kär` in `сәнгатькяр → sänğatkär`, `фидакарь → fidakär`, `ядкяр → yädkär`, and `пәрһизкяр → pärhizkär`. |
| `ля → lä` | `Тәгаля → Täğalä`, `ислях → isläx`, `хиляф → xiläf`, `Киляб → Kiläb`, `истикъляль → istiqläl`, `Һилял → Hiläl`, `иэтиляф → iʼtiläf`, `лязим → läzim`, `ляземлеге → läzemlege`, `имля → imlä`, `Әбел-Галя → Äbel-Ğalä`, `голяма → ğoläma`, `Игълям → İğläm`, `хәляс → xäläs`. In `мөляеманә → möläyemanä`, the `y` belongs to the following `е`. |
| `лля → llä` | `вәссәллям → wässälläm`, `фәлляхы → fälläxı`, `Миллят → Millät`, `Хәлляж → Xälläj`, and `әл-Хәлляҗгә → äl-Xälläcgä`. The last two preserve the distinction between `ж` and `җ`. |
| Other front-vowel readings | `мөкяләмә → möqälämä`, `сягать → säğat`, `иминят → iminät`, `сәляхиятләре → säläxiätläre`, `рәүҗият → räwciät`, `хөкүмәтгяһларың → xökümätğählarıñ`, and `Нязиф → Näzif`. |

Written vowel variants can remain distinct, as in `бәлягате → bäläğate` and `бәлагать → bälağat`, or `калямне → kalämne` and `кәляме → käläme`. In historical book titles, `салят → salät` gives `әс-салят → äs-salät`. The Arabic word *ṣalāt* has no glide, and the attested Tatar spelling `әс-саләт` supports the front vowel. [Tatar Academy etymological dictionary](https://suzlek.antat.ru/about/Etim2015.pdf) · [Quranic Arabic Corpus](https://corpus.quran.com/qurandictionary.jsp?root=Slw) · [Tatarstan Academy of Sciences, p. 23](https://www.antat.ru/ru/iyli/publishing/book/2024/%D0%A0%D1%83%D1%85%D0%B8-%D0%BC%D0%B8%D1%80%D0%B0%D1%81%2025-%20%D0%9C%D3%99%D0%B4%D1%80%D3%99%D1%81%D3%99%D0%BB%D3%99%D1%80.pdf#page=23)

</details>

### Apostrophes and hamza

<details>
<summary>Consonant softness, separating signs and hamza</summary>

§35 uses the apostrophe for hamza and for soft consonants after back vowels in Russian loans. The dataset uses the modifier-letter apostrophe `ʼ` for these readings, as in `Польша → Polʼşa`, `Ольга → Olʼga`, and `Севастопольдә → Sevastopolʼdä`. Other loan spellings can also preserve it, as in `автомобиль → avtomobilʼ`. In Russian transcriptions of Mandarin, it keeps syllable-final `нь` distinct from `н`, as in `Чэнь → Çenʼ` and `Шаньдун → Şanʼdun`. [Palladius correspondence table](https://aclanthology.org/www.mt-archive.info/10/AMTA-2012-Young.pdf#page=1)

§80 prints `Kreml` for the proper name and `kreml` for the common noun. We kept the usual softness mark for written `ль` in both uses, as in `Кремль → Kremlʼ` and `кремль → kremlʼ`. The same stem appears in `Кремльдә → Kremlʼdä` and `кремльләре → kremlʼläre`. Where the source spells the stem without `ь`, the target follows it, as in `Кремленә → Kremlenä`.

A separating `ь` before a vowel can be represented by the glide alone. Russian separating `ьи` gives `yi` in names and ordinary words, as in `Марьино → Maryino` and `семьи → semyi`. Examples in the draft use the glide alone, including `компьютер → kompyuter` and `пьеса → pyesa` (§§85, 92–93). The dataset follows the same pattern in `интервью → intervyu`, `тьютор → tyutor`, `премьер → premyer`, and `семья → semya`. Other examples include `Ильинка → İlyinka`, `Соловьёв → Solovyov`, and `Нью-Йорк → Nyu-York`. The sequences `жье` and `жья` give `jye` and `jya`, as in `Поволжье → Povoljye` and `Поволжья → Povoljya`, because `ж` stays hard. Each sign is considered separately in `Козьмодемьянск → Kozʼmodemyansk`. A printed apostrophe is retained when it belongs to a name or marks a boundary, as in `д'Артаньян → d'Artanyan` and `EMSD'та → EMSD'ta`. In `об'ектларын → obyektların`, the printed apostrophe serves as a hard sign and the target records the glide. [Russian Language Institute, §3](https://oross.ruslang.ru/paragraph/3)

Reviewed readings that preserve consonant softness as well as a glide use both `ʼ` and `y`. §35 shows both in `talʼyan` and `konʼyak` after back vowels. The dataset extends this spelling to separating `лья`, `нья`, `лье`, and `нье` in reviewed loans and borrowed names, including `Илья → İlʼya`, `клинья → klinʼya`, `ателье → atelʼye`, `Васильев → Vasilʼyev`, and `варенье → varenʼye`. In some front-vowel loans, the same distinction preserves the audible soft `l`, as in `рельеф → relʼyef`, `модельер → modelʼyer`, `бильярд → bilʼyard`, `трельяжи → trelʼyaji`, and `эскадрильялары → eskadrilʼyaları`.

The reviewed Cyrillic forms give `Вильям → Vilʼyam`, `Ильеус → İlʼyeus`, `Евсеньев → Yevsenʼyev`, and `Ельяново → Yelʼyanovo`. The latter two follow the printed names. In `Ланья → Lanʼya`, the mark records syllable-final `нь` and the ending follows the printed `я`. Kazan Federal University identifies the person as Ли Ланьи. [University directory](https://kpfu.ru/imoiv/institut-konfuciya/rukovodstvo)

The city and the politician after whom it was named share the stem in `Тольятти → Tolʼyatti` and `Тольяттиның → Tolʼyattinıñ`. Azatlıq uses `Tol'yatti` for the city. In the Bashkir poet’s surname, his published spelling `Кинйәбулатов` gives `Киньябулатовның → Kinyäbulatovnıñ`. [Azatlıq](https://www.azatliq.org/amp/737364.html) · [Bashkir edition of the poet’s work](https://kitaptar.bashkort.org/files/Арғымаҡта.%20Шиғырҙар,%20поэмалар.pdf#page=4)

In the reviewed loanwords and foreign names, `льо` and `ньо` are written `lʼo` and `nʼo`. The apostrophe marks softness before `o`, as in `батальон → batalʼon`, `павильон → pavilʼon`, `почтальон → poçtalʼon`, `гильотинада → gilʼotinada`, and `компаньоны → kompanʼonı`. The same spelling appears in `Михальовце → Mixalʼovtse`, `Мундиньо → Mundinʼo`, `Мурильоның → Murilʼonıñ`, and `Шильон → Şilʼon`. In `Хейньоки → Xeynyoki`, the glide corresponds to the Finnish `j` in *Heinjoki*. In `Казаньоргсинтез → Kazanʼorgsintez` and `Шамильоглу → Şamiloğlu`, the `о` begins a separate component. [Finnish place-name evidence](https://kaino.kotus.fi/www/verkkojulkaisut/julk54/Kannaksen_kylat.pdf#page=123)

The glide alone is sufficient for reviewed `рье` families such as `барьер → baryer`, `карьера → karyera`, `курьер → kuryer`, and `интерьерын → interyerın`. The same treatment applies to `дья` forms such as `судья → sudya` and `дьяконнар → dyakonnar`. These back-vowel examples depart from §35's convention for marking consonant softness. The dataset uses the glide alone in `стье` and `стья` forms such as `счастье → sçastye` and `листья → listya`, and in `статья → statya`, where the law in the reference PDF writes `statʼya`.

A separating hard sign in the reviewed Russian loans gives a glide without a separate apostrophe. We write `ъе → ye` in `объект → obyekt` and `ъю → yu` in `конъюнктура → konyunktura`, `адъюнкты → adyunktı` and `генерал-адъютантлар → general-adyutantlar`. This is a dataset decision about separation. A hard sign that represents hamza has a different function (§35). [Hard-sign review](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/J01b-proposals.tsv)

In `sent_034383`, `израильлеләр → izrailʼlelär` retains the printed soft sign before the consonant of the suffix (§57b). The variant `исраиллеләргә → israillelärgä` in `sent_010897` and `sent_039387` has с and no soft sign. [Historical example](audit/short-v1/decisions.md#c09--softness-before-a-consonant)

#### Reviewed hamza spellings

Hamza is a glottal stop that can be difficult to hear in everyday speech. Cyrillic can represent it with `э`, `ь`, or `ъ`, which also serve other purposes. We use `ʼ` for reviewed stems supported by the draft (§35), historical attestations, or the original Arabic. Once established, the mark carries through inflections. The reviewed `мәсәләләрне → mäsʼälälärne` has the same “issues” stem as `мәсьәләләрне → mäsʼälälärne`, including when the source omits ь. Both members of `мөэмин-мөэминә → möʼmin-möʼminä` retain the hamza.

| Family | Forms |
|---|---|
| Common stems | `җөрьәт → cörʼät`, `иэтиляф → iʼtiläf`, `маэмай → maʼmay`, `мәсьәлә → mäsʼälä`, `мәсьүл → mäsʼül`, `мөэмин → möʼmin`, `тәэкид → täʼkid`, `тәэсир → täʼsir`, `тәэсис → täʼsis` |
| Variants of `тәэмин` | `тәэмин → täʼmin`, `гәэмин → gäʼmin`, `теэмин → teʼmin`, `тээмин → teʼmin`, `төэмин → töʼmin`, `тәэ-мин → täʼ-min`, `тәэ → täʼ` before a page break |
| Variants of `мәсьәлә` | `мәсьә-ләдә → mäsʼä-lädä`, `мәсьәлсенә → mäsʼälsenä`, `масьолалере → masʼolalere`, `мәсьәләләрен → mäsʼälälären`, `мосьэлэлэрен → mosʼeleleren` |
| Variants of `мөәллиф` | `мөәллиф → möʼällif`, `мөәллифләре → möʼällifläre`, `мөәллифләренең → möʼällifläreneñ`, `мөэллифнең → möʼellifneñ` |
| Historical vocabulary and titles | `мәэзүн → mäʼzün`, `маэзун → maʼzun`, `мәэмүрләрендән → mäʼmürlärendän`, `мээмүриятләрендә → meʼmüriätlärendä`, `мөәссир → möʼässir`, `тәэссорат → täʼssorat`, `маэөз → maʼöz`, `фәридатилгыйшәэи → färidatilğıyşäʼi`, `Миръател-әхлак → Mirʼatel-äxlaq` |
| Transoxiana | The Arabic name *mā warāʾ al-nahr* establishes the hamza position. We preserve both adjacent vowels as printed in the Tatar variants, including `Мәварәэннәһер → Mäwaräʼennäher` and `Мавәраәннәһердә → Mawäraʼännäherdä`. [Encyclopaedia Iranica](https://www.iranicaonline.org/articles/mawara-al-nahr/) |
| Historical тәә- spellings | `Тәәссер → Täʼässer`, `тәәссерләрен → täʼässerlären`, and `тәәссеф → täʼässef` retain both written vowels. The dataset marks the hamza in Arabic تأثّر and تأسّف, including in the poem title. The title also appears as `Täässer` in a [published study](https://kpfu.ru/staff_files/F1953482485/Xlinguae_n1_2015.pdf#page=82). |
| Historical loans beginning with мөә- | `мөәзин → möʼäzin`, `мөәззине → möʼäzzine`, `мөәррих → möʼärrix`, `мөәссәсә → möʼässäsä`, `мөәккәд → möʼäkkäd`, and `мөәннәс → möʼännäs`. These stems retain the hamza between ö and ä in inflected forms. |
| Recitation, questions, and the religious observance | `кыйраәт → qıyraʼät`, `кыйраәтен → qıyraʼäten`, `сөаль → söʼal`, `сөаленә → söʼalenä`, and `Бәраәт → Bäraʼät`. The hamza position follows Arabic قراءة, سؤال, and براءة. |
| Names and Quran spellings | `Мәэмүн → Mäʼmün`, `Луэйи → Luʼeyi`, `Әбу Люьлюьә → Äbu Luʼluʼa`, `Яэҗүҗ → Yäʼcüc`, `Мәэҗүҗ → Mäʼcüc`, `Коръән → Qorʼän`, `Куръән → Qurʼän`, `Көрьән → Qörʼän` |
| Arabic quotations | `әсʻәлүкә → äsʼälükä`, `җәләʻә → cäläʼä`, `зәәъикат → zääʼiqat`, `ләһүәлбәләъүл → lähüälbäläʼül`. [Quran 3:185](https://quran.com/ali-imran/185) · [Quran 37:106](https://quran.com/as-saffat/106) |

Context distinguishes `Көрән → Qörʼän` for the Quran from `көрән → körän` for the color brown. The shorter spellings `Яҗүҗ → Yäcüc` and `Мәҗүҗ → Mäcüc` follow the written forms. In `кальга → qalğa`, we leave the softness of `l` implicit to avoid implying hamza at the position of Arabic ʿayn. [Tatar lexicology, p. 186](https://www.antat.ru/ru/iyli/publishing/book/2021/%D0%9B%D0%B5%D0%BA%D1%81%D0%B8%D0%BA%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D1%8F_3_%D1%82%D0%BE%D0%BC-%D0%A7.2%202018%20%281%29.pdf#page=186)

</details>

### ц and adjacent consonants

<details>
<summary>Position within a stem and consonant clusters</summary>

For adapted loans, §37 gives `s` at the beginning or end of a word and after a consonant, and `ts` between vowels. The position is evaluated within the stem, and the resulting spelling carries through Tatar endings.

| Case | Convention and examples |
|---|---|
| Position and context | `цирк → sirk`, `станция → stansiä`, `позиция → pozitsiä`, `абзацын → abzasın`. The two occurrences in `концентрация → konsentratsiä` have different readings. The `s` in `цинк → sink` carries through in `оцинкланган → osinklanğan`. Use `sentner` in Tatar and `tsentnerov` in the Russian phrase `15-18 центнеров с гектара`. Tatar explanatory glosses can use the adapted form, as in `бәя (цена) → bäyä (sena)`. Lexical readings give `плацдарм → plasdarm` and `полицмейстер → polismeyster`, while dialect transcription can retain `целтәр → tseltär`. |
| Shortened compounds | The expanded word can explain the shortened form. The `ц` is intervocalic in `специальный` and follows `н` in `концентрационный`, giving `спецвагон → spetsvagon` and `концлагерь → konslagerʼ`. The borrowed `блиц-` keeps `ts` in `блиц-сорауларга → blits-sorawlarğa`. |
| `цц` and `сц` | Doubled `ц` gives one `ts`, as in `пицца → pitsa`, `Ниццада → Nitsada`, `Гоцци → Gotsi`, and `инвестицция → investitsiä`. In `дисциплина → dissiplina`, `сц` gives `ss`. The established `сценарий → senariy` uses one `s`. |
| `цс` across a boundary | `ts` followed by a separate `s` gives `tss` in `Спецстрой → Spetsstroy`, `Монолитспецсервис → Monolitspetsservis`, and `Бельцский → Belʼtsskiy`. This preserves the compound or suffix boundary and distinguishes `Бельцский` from `Бельцкий`. [1940 newspaper printing of the law](https://electro.nekrasovka.ru/books/6149471/pages/1) |
| `ц` and `тц` in names | Names usually retain `ts` for recognition, as in `Цветаев → Tsvetayev`, `Казанцев → Kazantsev`, and `Ямал-Ненец → Yamal-Nenets` (§80 gives `Nenes`). Use one `ts` when `тц` represents a single affricate, as in `Хюнтцигер → Xyuntsiger` and `Кратц → Krats`. `Плётцензее`, `Плетцензее`, and `Плецензее` all give `Plyotsenzeye`, with `yo` and one `ts` across the variants. Established readings include `Франция → Fransiä` and the shared `s` in the surname `Герц → Gers` and the unit `герц → gers`. The export illustrates both readings in `Герцның → Gersnıñ` for the physicist and `мегагерц → megagers` for the frequency unit. [Plötzensee Memorial](https://www.gedenkstaette-ploetzensee.de/en/) |

</details>

### Names and places

<details>
<summary>Personal names, place names and ethnonyms</summary>

The Komi-Permyak river name keeps the same `v` in `Сылва → Sılva` and `Сылва-Ирень → Sılva-İrenʼ`. The Latin-script edition of a Tatar text uses `Sılva` when naming the two rivers together. [Tatar usage](https://speak.tatar/en/lit/tat/text/urta-uraldagy-tatar-atamalary-3/?a=latin) · [Study of river names in the Chusovaya basin](https://vidzanin.komikyv.com/linguistics/Permistica/Permistica-15_14.pdf#page=3)

In Tatar passages the reviewed place names use `Баграж → Bağraj` and `Чепкас → Çepqas`, including in `Баграж-Никольский авылы`. Russian passages use g and k for the respective consonants. In the bilingual notice the Russian heading has `Багряж → Bagryaj`, while its Tatar address has `Баграж → Bağraj`. Two other Tatar addresses use the source variant `Багряж авылы → Bağryaj awılı`.

#### Surnames in Tatar and Russian passages

Many Tatar surnames were adapted to Russian spelling. Those forms can lose `ң`, `җ`, `һ`, `ә`, `ү`, and `ө`, and Cyrillic `г` and `к` alone do not tell us whether the name uses `g` or `ğ`, or `k` or `q`. A Russian-style ending such as `-ев` can occur with either reading. Even when we can identify the person, the Cyrillic and the surrounding text may leave the intended pronunciation uncertain.

The same Cyrillic surname can have different targets. The export has `Камаева → Qamayeva` for the writer Ильмира Камаева and `Камаева → Kamayeva` for Камаева Надежда Федоровна in an official listing. A Russian quotation or reproduced document can also support a Russian reading for the same person. In a bare list or a short mixed-language fragment, the established form is the default. Added Tatar suffixes preserve the resolved stem, as in `Галиевнең → Ğalievneñ`. The surname ending keeps `v` in `Юнысов → Yunısov` and `Юнысовның → Yunısovnıñ` (§§30, 66). Russian-form patronymics likewise use `v` in the ending, as in `Маратовна → Maratovna` and `Равилевна → Rawilevna`. An attested pronunciation or a verified parallel name can help resolve difficult cases.

The dataset keeps `Камал → Qamal` for Галиәсгар Камал and the theater and streets named for him, including `Камалның → Qamalnıñ`. This is a deliberate departure from `Kamal` in §§19 and 84. Azatlıq uses `G. Qamal isemendäge teatr` for the same theater in Tatar Latin. [Azatlıq theater report](https://www.azatliq.org/a/821727.html)

For the writer Шәриф Камал, the dataset uses the same stem in `Камал → Qamal`, `Камалның → Qamalnıñ`, and the possessive `Камалы → Qamalı`. Azatlıq uses both `Şärif Qamal` and `Şärif Qamalnıñ`. The educator Зыя Камали also appears as `Qamali` in the dataset and in Tatar Latin usage. [Шәриф Камал in Azatlıq](https://www.azatliq.org/amp/810468.html) · [Зыя Камали in Azatlıq](https://www.azatliq.org/a/742311.html)

For the Bashkir writer Ринат Камал, the dataset uses `Rinat Kamal` and `Rinat Kamalnıñ`. A Bashkir-language study spells his name `Ринат Камал` and `Ринат Камалдың`. Bashkir distinguishes `К` and `Ҡ`, which supports initial `K` for this writer. [Ufa university publication, p. 127](https://uust.ru/media/documents/digital-publications/2023/327.pdf#page=127)

#### Other name conventions

| Decision | Examples |
|---|---|
| Recognize established forms | `Кави → Qawi` and `Егоров → Yegorov`. Examples of the Russified form include `Гилязев → Gilyazev` and `Гилязовага → Gilyazovağa`. The Tatar form appears in `Гыйләҗевнең → Ğıyläcevneñ`. |
| Omit the Russian softness mark in Tatar personal names | A non-separating `ь` in a Russian spelling of a Tatar given name, surname, or patronymic does not add a sound in the Tatar reading. Use the same rule in Tatar and Russian passages, as in `Илдар / Ильдар → İldar`, `Гыйльфанович → Ğıylfanoviç`, and `Абульханов → Abulxanov`. We preserved the original Cyrillic spelling and used the dataset’s glide and hamza conventions where either sound occurs. |
| Use the established reading of stage names | `Ильская → İlskaya` reflects the association with Tatar `ил` that Фатыйма describes in her memoir. The established theatre names `Болгарский → Bolgarskiy` and `Болгарская → Bolgarskaya` keep `g` in Tatar prose. Carry the stage name through Tatar suffixes, as in `Болгарскаяга → Bolgarskayağa` and `Шамильский → Şamilskiy`, `Шамильскийның → Şamilskiynıñ`. [Фатыйма Ильская’s memoir](https://kitaphane.tatarstan.ru/tat/ilskaya/st1.htm) · [Tatar theatre encyclopedia](https://tatarica.org/tat/razdely/kultura/iskusstvo/teatr/personalii/bolgarskaya-glsem) |
| Preserve the wording of a historical title | Хөсәен Фәезханов’s manuscript title `Касимский ханлыгы → Kasimskiy xanlığı` keeps `k` in its Russian adjective. In the Tatar village list pairing `Касим Итяев` with `Касимов авылы`, the shared stem gives `Qasim` and `Qasimov`. [Manuscript description](https://kazanutlary.ru/j-archive/journal-materials/2002-3/tarikh-bitlren-aktarganda) |
| Resolve soft signs in shared personal names from context | §35 explains softness after back vowels in Russian loans, as in `Ольга → Olʼga`. Shared names with front vowels are harder to resolve. The same Cyrillic spelling can have different readings, and a Tatar passage can still leave the reading unclear. Use the established Tatar reading where the context supports it, as in `Marsel` for `Марсель Галиев`. Use `Marselʼ` for `Марсель Кашен` and preserve the reviewed spellings `Василь → Vasilʼ` and `Гильман → Gilʼman`. When the reading remains uncertain, preserve the written distinction, as in `Марсель → Marselʼ` for the beekeeper identified only by his first name and `Рафаэль → Rafaelʼ` for the historian Степанов. |
| Attested Latin spellings | `Роальд Сәгъдиев → Roald Säğdiev`, `Кямал → Kemal`, `Альта → Alta`, `Ркаил → Rkail`, and `Хива → Xiva`. For `Азертюрк → Azertürk` and `Алявия → Aläviya`, keep the evidence from the original-language surname alongside the cues in the written source. [University of Maryland](https://www.umdphysics.umd.edu/directory/faculty/emeritus.html?start=5) · [Xiva city administration](https://gov.uz/oz/xivashahar/pages/about) |
| Foreign names following the Cyrillic spelling | `Голль → Gollʼ` keeps both consonants and the final softness mark through inflection, as in `Голльның → Gollʼnıñ`. `Эйзенхауэр → Eyzenxauer` follows the Cyrillic transcription by analogy with §76, note 4. The historical names `Бьярмия → Byarmiä` and `Бьярмланд → Byarmland` share the stem `Byarm-`. |
| Keep the established vowel or glide | The surname `Яушев → Yauşev` keeps `au` in `Яушевлар → Yauşevlar` and `Яушевләр → Yauşevlär`. Other examples include `Рәүф → Räüf`, `Гаптерәүф → Ğapteräüf`, `Гатаулла → Ğataulla`, and `Гатауллин → Ğataullin`. Different written vowels give `Вәдим → Vädim` and `Вадим → Vadim`. Both `Нәккаш` and `Нәкъкаш` give `Näqqaş`, with a doubled `q` through the family. [Burbiel’s Tatar grammar](https://ibtrussia.org/sites/default/files/files/TTR_Gram_R_web.pdf) · [World Calligraphy Museum](https://www.calligraphy-museum.com/en/participants/ru/Nazip_Ismagilov) |
| Preserve the established `ия` reading | `Гафият → Ğafiät`, `Бахтияр → Baxtiär`, and `Бәхтияр → Bäxtiär` use compact `iä`. `Нияз → Niaz` and `Рияз → Riaz` use compact `ia` for back `a`. The personal names `Даниял → Daniäl` and `Данияр → Daniar` likewise use `iä` and `ia`, respectively. `Кемиярви → Kemiyarvi` retains the glide. |
| Keep written place-name endings | Use `Томск → Tomsk` and `Томскида → Tomskida` according to the source, preserving final `-ск` where §62 adds a vowel. Use `ka` inside a place name such as `Цыбулевка → Tsıbulyovka` or `Демидовка → Demidovka`. The written dative `-ка` after borrowed `k` or `g` gives `-ka`, as in `Колчакка → Kolçakka`, `Нью-Йоркка → Nyu-Yorkka`, and `Люксембургка → Lyuksemburgka` (§58). The same surname with written `-га` gives `Люксембургга → Lyuksemburgğa`. After `v`, the dative gives `qa`, as in `Козинцевка → Kozintsevqa` and `Грызловка → Grızlovqa`. In the appeals addressed to Б. В. Грызлов, the initials and their spacing follow the source. |
| Respect variants and context | The Nurlat settlement is written `Елаур → Yelaur`. Another reviewed place name is `Нокса → Noksa`. `Колосау → Kolosaw` and `Колосовка → Kolosovka` preserve the two written names. The Crimean peninsula gives `Крым → Qırım`. The wartime settlement keeps its Russian stem in `СТАРЫЙ КРЫМНЫ → STARIY KRIMNI`. [Tatarstan place-name register for Нокса](https://toponym.antat.ru/toponym/1476) · [Tatarica on Crimea](https://tatarica.org/tat/razdely/istoriya/srednie-veka/gosudarstva/kyrym-hanlygy) |

Ethnonyms can also depend on context. Use `казаклар → qazaqlar` for Kazakhs and `казаклар → kazaklar` for Cossacks. The place name gives `Казаклар → Kazaklar`. Use `калмык → qalmıq` and `калмыклар → qalmıqlar` for the Tatar ethnonym, with `k` in the Russian forms `Калмыкия → Kalmıkiä` and `Калмыков → Kalmıkov`. [Tatar explanatory dictionary](https://speak.tatar/en/dict/tat-tat/qazak/) · [Tatarica on the Don Cossacks](https://tatarica.org/tat/razdely/istoriya/srednie-veka/znachimye-sobytiya/1670-1671-ellardagy-krstiyannr-kuzgalyshy)

The Tatar ethnonym has ğ in `татар-монголлар → tatar-monğollar`. The country name has g in `Бурят-Монголиянең → Buryat-Mongoliäneñ`. This distinction follows usage in the corpus. The same attention to the referent preserves g in the economist’s surname `Туган-Барановский → Tugan-Baranovskiy`.

For the gemstone, the Academy gives `якут → yakut`, as in `җәүһәр-якутлардан → cäwhär-yakutlardan`. The geographer Yāqūt al-Ḥamawī gives `Якут әл-Хәмәви → Yaqut äl-Xämäwi`. [Academy dictionary, RUBY](tests/antat_gold_reference_cases.py#L8689) · [Library of Congress](https://www.loc.gov/item/2021666167/)

#### Names and titles from other languages

Neighboring Cyrillic alphabets and older newspaper transcriptions sometimes use letters or spellings unfamiliar in Tatar. The target uses Zamanalif spellings guided by the identifiable name, as in Bashkir `Киҫәкбикә → Kisäkbikä` and the Chuvash newspaper title `Ял пурнӑҫӗ → Yal purnase`. Distinct historical transcriptions can remain visible, as in `Юряпян-Ярви → Yuryapyan-Yarvi` and `ЯЮРЯПЯЯН-ЯРВИ → YAYURYAPYAYAN-YARVİ`.

</details>

### Abbreviations, units, and symbols

<details>
<summary>Initialisms, units, printed short forms and honorifics</summary>

The abbreviated stem retains its case through suffixes, as in `КДУ → QDU` and `КДУның → QDUnıñ`. The expanded form determines the reading in language-dependent cases. `КАИ → QAİ` stands for Tatar *Qazan aviatsiä institutı*, while `КАИ → KAİ` stands for the Russian name. The reviewed bases below retain their spelling through inflection, as in `ЮНЕСКОның → YuNESKOnıñ` and `ЕГРИПка → YEGRİPqa`.

| Cyrillic base | Zamanalif base | Basis |
|---|---|---|
| `АВИА` | `AVİA` | In the company name Камдорстрой АВИА. |
| `АУ` | `AU` | In `sent_022428`, the status of the Patriot centre supplies the initials of *автономное учреждение*. The ordinary Tatar word `ау` gives `aw`. [Institutional context](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/C07-proposals.tsv) |
| `ВАМИН` | `VAMİN` | In the company name ВАМИН Татарстан. |
| `ЕГИС` | `YEGİS` | Regional electronic health system. The locative in `ЕГИСТа → YEGİSTa` retains the printed capital `Т`. [Tatarstan health ministry](https://minzdrav.tatarstan.ru/file/pub/pub_3684137.pdf#page=25) |
| `ЕГИССО` | `YEGİSSO` | Russian administrative initialism with initial `YE` and dotted `İ`. |
| `ЕГРИП` | `YEGRİP` | The same reading of Russian `Е` and `И`. |
| `ЕГРН` | `YEGRN` | Russian real estate register in the reviewed passages. |
| `ЕГРП` | `YEGRP` | Russian register of rights. |
| `ЕГРЮЛ` | `YEGRYUL` | Russian register of legal entities. The initial `Ю` in *юридических* gives `YU`. |
| `ЕДВ` | `YEDV` | One-time cash payment in this passage. |
| `ЕДДС` | `YEDDS` | Unified duty and dispatch service. |
| `ЕлАЗ` | `YelAZ` | The dataset preserves written `Ел-` and uppercase `АЗ`. The related company name gives `Елазстрой → Yelazstroy`. §89 gives `AlAZ` from *Alabuğa avtomobil zavodı*. |
| `ЕМСД` | `YEMSD` | The printed four-letter form takes `YE` from Russian *единая*, including before a Tatar suffix. The parallel instructions print Latin `EMSD`. |
| `ЕПГУ` | `YEPGU` | Russian public services portal. |
| `ЕСИА` | `YESİA` | Identification and authentication system. |
| `КАИ-КНИТУ` | `KAİ-KNİTU` | The paired Russian names are Казанский авиационный институт and Казанский национальный исследовательский технический университет. The [university](https://90.kai.ru/) uses the reverse order. Keep the order and hyphen printed in the passage. |
| `КПСС` | `KPSS` | The Russian initials of *Коммунистическая партия Советского Союза* retain `K` before a Tatar suffix. |
| `КТ`, `МРТ` | `KT`, `MRT` | The stroke passage refers to CT and MRI scans. In a separate course description the author defines `КТ` as контроль төре, also `KT`. |
| `РОК` | `ROK` | Российская организационная комиссия. The borrowed stem takes `-ka` in `РОКка → ROKka` (§58). |
| `ТАИФ` | `TAİF` | The Cyrillic company name retains dotted `İ`, including in `ТАИФ-НК → TAİF-NK`. |
| `ТТОКИТК` | `TTOQİTK` | The construction inspectorate uses this form in `sent_011609` and `sent_024634`. We infer the expansion from the department name in `sent_015173`, *төзелеше тәмамланган объектларны кабул итү тәртибенә күзәтчелек*. The first К comes from *qabul* and the second from *küzätçelek*. [Evidence](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/J05-proposals.tsv) |
| `ЮНЕСКО` | `YuNESKO` | Printed in §88. |
| `ЮХИДИ` | `YuXİDİ` | Printed in §88 from *yul xäräkäte iminlege däwlät inspeksiäse*. |

For an initialism formed from a Tatar phrase, each expanded word supplies its first Latin letter. This gives one `Y` for a word beginning with `Е`, `Я`, or `Ю` when its Latin form starts with `y`. The expanded words also determine choices such as `k/q` and `g/ğ`. An initialism carried over in its Russian form uses Russian-loan letter mappings, including `Я → YA`, `Ю → YU`, and `Е → YE` where the Russian reading has the glide. Administrative identifiers follow the established forms below. For example, `КамгэсЗЯБ → KamgesZYAB` uses `YA` for the `Я` in *завод ячеистых бетонов*. [Naberezhnye Chelny business reporting](https://chelny-biz.ru/news/635324/)

Two lecture announcements use `БИО-ЯМР → BİO-YAMR`. The Russian abbreviation stands for *ядерный магнитный резонанс*. [KFU laboratory](https://kpfu.ru/physics/struktura/kafedry/mrs/nmr/yadernyj-magnitnyj-rezonans-2834.html)

| Tatar initialism | Expanded phrase | Latin form |
|---|---|---|
| `БВС` | Бөек Ватан сугышы | `BWS` with `W` from `Watan`. |
| `БККШӘ` | `бакчачылык` supplies `B`. The paired `ЯККШӘ` supports the reading `коммерциягә карамаган ширкәт әгъзасы` for the shared initials. | `BKQŞÄ` |
| `БМКӘКБ` | Likely [баш мие кан әйләнешенең кискен бозылуы](https://tatar-inform.tatar/news/tabib-insult-belan-avyrucylar-arasynda-yaslar-kubaide-5931246), inferred from the stroke passage. | `BMQÄKB` from `qan` and `kisken`. |
| `ГАЖ` | гавами акционерлык җәмгыяте, printed with final `Ж` | `ĞAJ` |
| `ГАҖ` | гавами акционерлык җәмгыяте | `ĞAC` |
| `ГМЧ` | гаммәви-мәгълүмат чаралары | `ĞMÇ` with `Ğ` from `ğammäwi`. |
| `ГӨКҺАӘДП` | The first word, `гомер`, supplies Ğ. The target retains the printed Ә even though the corresponding word in the passage is `мөһим`. | `ĞÖKHAÄDP` |
| `ГТТӨҖ` | [Гомумтатар төбәк тарихын өйрәнүчеләр җәмгыяте](https://tatar-congress.org/turynda/btk/gomumtatar-tobek-tarihyn-oyrenycheler-zhemgyyate/) | `ĞTTÖC` from `Ğomumtatar`. The separate `нең` in `sent_029130` stays separate. |
| `ГТХКһәмЯКТИК` | emergency and fire-safety commission abbreviations joined by `һәм` | `ĞTXKhämYQTİK` |
| `ГХ` | `гадәттән тыш хәл` and the parallel Russian `ЧС` identify an emergency in `sent_019999`. The two printed initials are preserved. | `ĞX`, alongside `ГТХ → ĞTX` when all three letters appear. |
| `ЕС` | Европа Советы in the Congress of Local and Regional Authorities passage and Европа Союзы in the Russia–EU plenary title | `YS` |
| `ҖК`, `ҖКның` | Җинаять кодексы, Җир кодексы or җирлекара китапханәсе, depending on the passage | `CK`, `CKnıñ`. [Context and evidence](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/source-review.md#s03) |
| `ҖЭҮ-1` | җылылык электр үзәге in the Kazan tariff notice (`sent_019309`). The source now has initial `Җ` in place of `Ж`. | `CEÜ-1`. [Tariff evidence](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/index.md#L448) |
| `КДТУ-КАИ` | Казан дәүләт техник университеты — Казан авиация институты | `QDTU-QAİ` from `Qazan` in both names. |
| `КҖП` | күптармаклы җитештерү предприятиесе | `KCP` |
| `КИУ` | [Казан ислам университеты](https://tatar-inform.tatar/news/kazanda-xv-yakupov-ukulary-uzdy-5929300) in the passages about the Quran training centre, teachers and rector | `QİU` from `Qazan`. |
| `КИЭП` | Кабул итү эвакуация пункты | `QİEP` |
| `ККК` | каты коммуналь калдыклар | `QKQ` |
| `КУУГ` | коммуникатив универсаль уку гамәлләре | `KUUĞ` |
| `КФУ` | Казан федераль университеты | `QFU`, from `Qazan`, as in `КФУның → QFUnıñ`. In `К(П)ФУ → K(P)FU`, the parenthetical П signals Russian Казанский (Приволжский) федеральный университет. The Tatar name has Идел буе in that position. The whole abbreviation keeps its Russian reading even in a Tatar sentence. |
| `КФУ` | күпфункцияле үзәк, printed with final `У` | `KFU`, from `küp`, with `U` for the written `У`. |
| `КУП` | кече һәм урта предприятиеләр. The first word gives `K` from `keçe`. The two notices print the plural ending separately. [Both notices](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c12) | `KUP`, as in `КУП ләр → KUP lär`. |
| `КФҮ` | күпфункцияле үзәк | `KFÜ`, as in `КФҮга → KFÜğa`. |
| `КХР`, `КХРның` | Кытай Халык Республикасы | `QXR`, `QXRnıñ` |
| `РИИ` | [Россия ислам институты](https://tatar-inform.tatar/news/kazanda-xv-yakupov-ukulary-uzdy-5929300), paired with КИУ in the rector’s title | `Rİİ` |
| `СЮКБОларда` | социаль юнәлешле коммерциячел булмаган оешмалар | `SYKBOlarda` |
| `ТАКШ` | Төньяк Америка Кушма Штатлары, a historical abbreviation for the United States | `TAQŞ` |
| `ТКӨМСГАБ` | [Тел культурасы өлкәсендә милли сәясәтне гамәлгә ашыру бүлеге](https://metshin.com/tt/posts/29331) | `TKÖMSĞAB` from `kultura` and `ğamälgä`. |
| `ТТГК` | татар телен гамәлгә кую, explicitly defined in the monograph that also quotes the commission | `TTĞQ` |
| `ТРЯИФ` | Татарстан Республикасы яшьләр иҗтимагый фонды, here «Сәләт» | `TRYİF` |
| `ТХА` | Likely Татарстан халыклары Ассамблеясы alongside ТХДЙ in the [Kazan programme](https://pravo.tatarstan.ru/file/npa/2025-04/1611230/npa_1611231.pdf#page=21). In adaptive sports the same initials mean [терәк-хәрәкәт аппараты](https://edu.tatar.ru/upload/storage/org1745/files/Программа%20Вераксы%20От%20рождения%20до%20школы%20%28в%20переводе%20на%20тат%20язык%29.pdf#page=153). | `TXA` in both contexts. |
| `ТХДЙ` | [Татарстан халыклары Дуслыгы йорты](https://addnt.ru/tt/tatarstan-khalyklary-duslygy-yortynd/). The programme’s `ТХДИ` was corrected to `ТХДЙ` to match the institution’s own abbreviation. | `TXDY` with `Y` from `yortı`. |
| `ТЯГ` | Татарстан — яңа гасыр | `TYĞ` |
| `ҮО` | Үзәк Орган in the party press passages | `ÜO`. Parallel references helped identify three apparent `YO` or `YО` forms. [Source decisions](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/J06-applied.json) |
| `ҮЯВ`, `ҮЯВдә` | үпкәләрне ясалма вентиляцияләү | `ÜYV`, `ÜYVdä` |
| `ФДКУГА` | федераль дәүләт казна учреждениесе, with uppercase dative `-ГА` | `FDKUĞA` |
| `ЭЯСС` | likely эшче яшьләрнең социалистик союзы | `EYSS` |
| `ЮВЛдан` | югары вольтлы линия | `YVLdan` |
| `ЮМР` | The district name supplies a single Y in the reviewed Ютазы and Югары Ослан municipal passages. The printed МР supplies MR. | `YMR` |
| `ЮЙК` | юл йөрү кагыйдәләре | `YYQ` |
| `ЯАЖ` | ябык акционерлык җәмгыяте, printed with final `Ж` | `YAJ` |
| `ЯАҖ` | ябык акционерлык җәмгыяте | `YAC` |
| `ЯД` | [Яңа дөнья](https://www.jw.org/tt/китапханә/изге-язмалар/nwt/кушымта-ә/) in the citation of Ecclesiastes 9:11 | `YD` with one `Y` from `Yaña`. |
| `ЯККШӘ` | яшелчәчелек коммерциягә карамаган ширкәт әгъзасы | `YKQŞÄ` |
| `ЯҮМР` | Яшел Үзән муниципаль районы | `YÜMR` |

In `sent_010689` the municipal office appears twice, as `ҖММИ → CMMİ` and `ҖММИгә → CMMİgä`. The inflected form supports restoring the initial Җ in the first mention. In `sent_025729` the fragment gives too little context to expand `ЖК`, so we kept `ЖК → JK`. The distinction between `ж → j` and `җ → c` also applies to initials. [Source comparisons](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/source-review.md#s03) · [Expanded forms](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/judgment.md#j12)

Short forms retain source punctuation and spacing. `ю.к.к. → y.k.k.` abbreviates *юнәлеш төрләренең күзәтелү күләме*, and `а/ю → a/y` abbreviates *автомобиль юлы*. Personal initials also use compact letters, as in the `Ю → Y` of `В.Ю Төхвәтуллинның`, with the source dots preserved.

| Rule | Examples |
|---|---|
| Land area | The unit `га → ga` represents `гектар → gektar`. In `sent_013456` both `18 702,4 га` and `1 га өчен` use `ga`. Compare the dative ending in `гектарга → gektarğa` (§16). [Land records](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c02) |
| Radon activity | The dataset retains `Бк → Bk` in both limits printed as `200 Бк/куб. м → 200 Bk/kub. m`. This is a transcription choice. The [international unit symbol](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf/fcf090b2-04e6-88cc-1149-c3e029ad8232?download=true&t=1780473476314&version=6.1#page=165) is `Bq`. Unrelated municipal reference codes also retain `Bk`. |
| Formula labels | In the vegetation damage formula, `Ү-зыян → Y-zıyan` uses Latin `Y` for the damage amount alongside `S` and `k`. In `СС-үсемлекнең → SS-üsemlekneñ` the intended symbol is uncertain, so both printed letters retain their regular reading. |
| `Ц → TS` in initialisms | `МФЦ → MFTS`, `ТЭЦ → TETS`, `ЦК → TSK`, `ЦКС → TSKS`, `ЦВР → TSVR`, `ВЦИК → VTSİK`, `ЦНИИгеолнеруд → TSNİİgeolnerud`, `ТатЦИК → TatTSİK`, `ЦОДны → TSODnı`, `МФЦга → MFTSğa`, `ЦКлары → TSKları`. The model identifier gives `Ц20 → Ts20`. |
| Adjacent initials | Each initial contributes its letters, giving `ВЦСПС → VTSSPS`, `ВЦСПСның → VTSSPSnıñ`, `ЦСУ → TSSU`, `КЦСР → KTSSR`, `ЦСКА → TSSKA`, and `НТЦ → NTTS`. |
| Units and contextual short forms | The expanded term gives `150 ц → 150 s` for centners, `50 Гц → 50 Gs` for hertz, and `ц/б → s/b` for cement concrete. Price labels use the initial of `цена → sena`, giving `Сбц → Sbs` and `РЦ → RS`. |
| Scientific symbols and Roman numerals | The target uses conventional Latin symbols such as `37 °С → 37 °C`. The nutrition table uses `кДж → kJ`. Chemistry units give `кДж/моль → kJ/mol` and `10 моль → 10 mol`. Retain the softness mark in the inflected noun `мольләрен → molʼlären` and town name `Моль → Molʼ`. Source `рН` was repaired to `pH`. In numeral contexts, lookalikes yield Latin numerals, as in `ХХ → XX`, `ХІХ → XIX`, and `ХΙХ → XIX`. The last example contains a Greek capital iota. |
| Original script | Latin `FIFA` stays `FIFA`. Cyrillic `ФИФА` gives `FİFA`, with dotted `İ` for `И`. |

#### Printed short forms

The reviewed passages preserve the periods and spacing of each form. In the editorial note `Ред.* → Red.*`, the asterisk follows the abbreviation.

| Printed source | Zamanalif |
|---|---|
| `акад.` | `akad.` |
| `б.` | `b.` (бит, page, §91) |
| `б. э.` | `b. e.` |
| `б.э.к.` | `b.e.k.` |
| `доц.` | `dots.` |
| `мед`<br>`Мед` | `med`<br>`Med` |
| `обл` | `obl` |
| `пос.` | `pos.` |
| `проф.` | `prof.` |
| `ред.`<br>`Ред.` | `red.`<br>`Red.` |
| `т.п.`<br>`т. п.` | `t.p.`<br>`t. p.` |
| `табл.` | `tabl.` |
| `экз.` | `ekz.` |
| `һ.б`<br>`һ. б` | `h.b`<br>`h. b` |
| `һ.б.`<br>`һ. б.`<br>`һ. б.`<br>`һ.  б.` | `h.b.`<br>`h. b.`<br>`h. b.`<br>`h.  b.` |
| `һ.б.ш.`<br>`һ.б. ш.`<br>`һ. б. ш.` | `h.b.ş.`<br>`h.b. ş.`<br>`h. b. ş.` |

#### Islamic honorifics

After a Sufi teacher’s name, `(кс) → (qs)` represents *коддисә сиррух* in `sent_031453` and `sent_037521`. An administrative identifier keeps `10-132/кс → 10-132/ks`. [Source and context](audit/short-v1/decisions.md#c06--abbreviations)

These forms preserve the written spacing, dots, and parentheses. The blessing for Muhammad appears as `с.г.в. → s.ğ.w.`, `с. г. в. → s. ğ. w.`, `сгв → sğw`, `с.г.с. → s.ğ.s.`, and `сагв. → sağw.`. Both `с.г.в.с.` and `с.г.у.с.` give `s.ğ.w.s.`. Tatar endings stay outside parentheses, as in `(с.г.в.)нең → (s.ğ.w.)neñ`. The ligature `ﷺ` is preserved, and `г.с. → ğ.s.` abbreviates `галәйһиссәләм` (“peace be upon him”). [Миллият сүзлеге](https://kazanutlary.ru/images/uploads/ckeditor/pdf/5f1dc303af351_2004_5.pdf#page=173)

</details>

<details>
<summary>Alphabetical index of suffix-free abbreviation spellings</summary>

The bases `ДМС`, `КДАТУ`, `КДМУ`, `МСЧ`, `СРН`, `ССП`, `ССҖБ`, `ТРП`, `ХБДР` and `ХГФ` were inferred from suffixed forms in the reviewed passages, including `ДМСда` and `КДАТУның`. Both occurrences of `КМР` give `QMR` in the same municipal document. The passages leave the district unidentified.

The reviewed forms `ДАИның`, `КНИАТның`, `КРАЗлар`, `КХДРның` and `СВОда` supply the corresponding bases below. The health-service passage gives standalone `ЭСС → ESS`. The two bases in `ГТХКһәмЯКТИК` have separate entries. Abbreviations used as ordinary words appear under their lowercase bases, including `вуз` and `колхоз`.

The index lists Cyrillic bases for mixed-script lookalikes where the context identifies the abbreviation. The tractor stations give `MTC → MTS`, the Soviet references give `CCCP → SSSR`, `TACCP → TASSR` and `TACСРда → TASSRda`, and the broadcaster gives `THB → TNV`. A repeated affiliation in the same list establishes `ΡΦ ΧΤΦΑ ТТБ → RF XTFA TTB`. In `sent_002084`, the sports school list contains both `TP AMP` and `ТР АМР`. Both give `TR AMR`, as in the parallel list in `sent_012867`. [Mixed-script abbreviations](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c14)

| Source base | Zamanalif base |
|---|---|
| `COVID` | `COVID` |
| `FIFA` | `FIFA` |
| `FISU` | `FISU` |
| `GSM` | `GSM` |
| `ISBN` | `ISBN` |
| `SMS` | `SMS` |
| `ААЖ` | `AAJ` |
| `ААҖ` | `AAC` |
| `АГНКС` | `AGNKS` |
| `АГРС` | `AGRS` |
| `АЖ` | `AJ` |
| `АЗС` | `AZS` |
| `АИС` | `AİS` |
| `АКШ` | `AQŞ` |
| `АМР` | `AMR` |
| `АО` | `AO` |
| `АПК` | `APK` |
| `АСЛН` | `ASLN` |
| `АСОП` | `ASOP` |
| `АССР` | `ASSR` |
| `АТГБП` | `ATĞBP` |
| `АТИ` | `ATİ` |
| `АТК` | `ATK` |
| `АХК` | `AXK` |
| `АЭС` | `AES` |
| `АҖ` | `AC` |
| `БАМ` | `BAM` |
| `БАССР` | `BASSR` |
| `БВИ` | `BVİ` |
| `БВС` | `BWS` |
| `БГ` | `BG` |
| `БГБ` | `BĞB` |
| `БГББ` | `BĞBB` |
| `БГТО` | `BGTO` |
| `БДБ` | `BDB` |
| `БДИ` | `BDİ` |
| `БДКМР` | `BDKMR` |
| `БИҮ` | `BİÜ` |
| `БК` | `BK` |
| `БКДХ` | `BKDX` |
| `БКП` | `BKP` |
| `Бк` | `Bk` |
| `БМКӘКБ` | `BMQÄKB` |
| `БМО` | `BMO` |
| `БМР` | `BMR` |
| `БРИКС` | `BRİKS` |
| `БРТ` | `BRT` |
| `БСЭ` | `BSE` |
| `БТИ` | `BTİ` |
| `БТК` | `BTK` |
| `БҮБК` | `BÜBK` |
| `ВДГО` | `VDGO` |
| `ВДНХ` | `VDNX` |
| `ВИЧ` | `VİÇ` |
| `ВКГП` | `VKGP` |
| `ВКП` | `VKP` |
| `ВЛКСМ` | `VLKSM` |
| `ВНИИДАД` | `VNİİDAD` |
| `ВРП` | `VRP` |
| `ВСК` | `VSK` |
| `ВУЗ` | `VUZ` |
| `ВЦИК` | `VTSİK` |
| `ВЦСПС` | `VTSSPS` |
| `ВЧК` | `VÇK` |
| `ГАУЗ` | `GAUZ` |
| `ГБЧ` | `GBÇ` |
| `ГДР` | `GDR` |
| `ГИС` | `GİS` |
| `ГИСОГД` | `GİSOGD` |
| `ГИХЛ` | `GİXL` |
| `ГКБК` | `GKBK` |
| `ГКК` | `GKQ` |
| `ГКС` | `GKS` |
| `ГКУ` | `GKU` |
| `ГКФ` | `GKF` |
| `ГЛР` | `GLR` |
| `ГМЧ` | `ĞMÇ` |
| `ГНД` | `GND` |
| `ГОЗНАК` | `GOZNAK` |
| `ГОСТ` | `GOST` |
| `ГОЧС` | `GOÇS` |
| `ГОЭЛРО` | `GOELRO` |
| `ГПП` | `GPP` |
| `ГРК` | `GRK` |
| `ГРКЦ` | `GRKTS` |
| `ГРП` | `GRP` |
| `ГРПШ` | `GRPŞ` |
| `ГРЭС` | `GRES` |
| `ГСМ` | `GSM` |
| `ГТИ` | `GTİ` |
| `ГТО` | `GTO` |
| `ГТРК` | `GTRK` |
| `ГТС` | `GTS` |
| `ГТТӨҖ` | `ĞTTÖC` |
| `ГТХ` | `ĞTX` |
| `ГТХК` | `ĞTXK` |
| `ГТХМ` | `ĞTXM` |
| `ГУ` | `GU` |
| `ГУЛАГ` | `GULAG` |
| `ГУМ` | `GUM` |
| `ГХ` | `ĞX` |
| `ГХАТ` | `GXAT` |
| `ГЭС` | `GES` |
| `Гкал` | `Gkal` |
| `ГӨКҺАӘДП` | `ĞÖKHAÄDP` |
| `ДАИ` | `DAİ` |
| `ДАССО` | `DASSO` |
| `ДАССУ` | `DASSU` |
| `ДАСУ` | `DASU` |
| `ДАУ` | `DAU` |
| `ДАУЗ` | `DAUZ` |
| `ДБУ` | `DBU` |
| `ДЗОТ` | `DZOT` |
| `ДК` | `DK` |
| `ДКР` | `DKR` |
| `ДКУ` | `DKU` |
| `ДМС` | `DMS` |
| `ДМТ` | `DMT` |
| `ДНД` | `DND` |
| `ДНК` | `DNK` |
| `ДНТ` | `DNT` |
| `ДОСААФ` | `DOSAAF` |
| `ДОСАРМ` | `DOSARM` |
| `ДОТ` | `DOT` |
| `ДОУ` | `DOU` |
| `ДПК` | `DPK` |
| `ДПО` | `DPO` |
| `ДРСУ` | `DRSU` |
| `ДСНТ` | `DSNT` |
| `ДТИ` | `DTİ` |
| `ДТК` | `DTK` |
| `ДТС` | `DTS` |
| `ДУ` | `DU` |
| `ДФК` | `DFK` |
| `ДЭБХИ` | `DEBXİ` |
| `ДЮСШ` | `DYUSŞ` |
| `ЕВРОРАИ` | `YEVRORAİ` |
| `ЕИА` | `YEİA` |
| `ЕЭС` | `YEES` |
| `ЖБК` | `JBK` |
| `ЖК` | `JK` |
| `ЖЧЖ` | `JÇJ` |
| `ЗАГС` | `ZAGS` |
| `ЗВКС` | `ZVKS` |
| `ЗЗТСЧС` | `ZZTSÇS` |
| `ЗМР` | `ZMR` |
| `ЗОУИТ` | `ZOUİT` |
| `ЗП` | `ZP` |
| `ЗРТ` | `ZRT` |
| `ИАБС` | `İABS` |
| `ИВЛ` | `İVL` |
| `ИВФ` | `İVF` |
| `ИККИ` | `İKKİ` |
| `ИКТ` | `İKT` |
| `ИМБТ` | `İMBT` |
| `ИНН` | `İNN` |
| `ИТАР` | `İTAR` |
| `ИТИС` | `İTİS` |
| `ИТК` | `İTK` |
| `ИЭУП` | `İEUP` |
| `ИЮПАК` | `İYUPAK` |
| `КАИ` | `QAİ` (Tatar), `KAİ` (Russian) |
| `КАМАЗ` | `KAMAZ` |
| `КАПО` | `KAPO` |
| `КБМ` | `KBM` |
| `КВД` | `KVD` |
| `КВЖД` | `KVJD` |
| `КВЗ` | `KVZ` |
| `КВН` | `KVN` |
| `КВР` | `KVR` |
| `КВСР` | `KVSR` |
| `КГБ` | `KGB` |
| `КГМИ` | `KGMİ` |
| `КГМУ` | `KGMU` |
| `КДАТА` | `QDATA` |
| `КДАТУ` | `QDATU` |
| `КДАХА` | `QDAXA` |
| `КДМУ` | `QDMU` |
| `КДН` | `KDN` |
| `КДПИ` | `QDPİ` |
| `КДПУ` | `QDPU` |
| `КДТУ` | `QDTU` |
| `КДХ` | `KDX` |
| `КДЭУ` | `QDEU` |
| `КИМ` | `KİM` |
| `КИСИ` | `KİSİ` |
| `КИУ` | `QİU` |
| `ККП` | `QKP` |
| `КМПО` | `KMPO` |
| `КМР` | `QMR` |
| `КНД` | `KND` |
| `КНИАТ` | `KNİAT` |
| `КНИТУ` | `KNİTU` |
| `КНС` | `KNS` |
| `КОСГУ` | `KOSGU` |
| `КП` | `KP` |
| `КПК` | `KPK` |
| `КПКГ` | `KPKG` |
| `КПО` | `KPO` |
| `КПП` | `KPP` |
| `КПРФ` | `KPRF` |
| `КПСС` | `KPSS` |
| `КРАЗ` | `KRAZ` |
| `КРС` | `KRS` |
| `КСКТ` | `KSKT` |
| `КСП` | `KSP` |
| `КСХИ` | `KSXİ` |
| `КТ` | `KT` |
| `КТМР` | `KTMR` |
| `КУП` | `KUP` |
| `КУТВ` | `KUTV` |
| `КУЭ` | `KUE` |
| `КФХ` | `KFX` |
| `КФЭИ` | `KFEİ` |
| `КХДР` | `KXDR` |
| `КХЛ` | `KXL` |
| `КХР` | `QXR` |
| `КХТИ` | `KXTİ` |
| `КХФ` | `KXF` |
| `КамАЗ` | `KamAZ` |
| `КоАП` | `KoAP` |
| `ЛГКК` | `LGKQ` |
| `ЛДПР` | `LDPR` |
| `ЛКК` | `LKQ` |
| `ЛКСМ` | `LKSM` |
| `ЛКФ` | `LKF` |
| `ЛПУ` | `LPU` |
| `ЛХР` | `LXR` |
| `ЛЭП` | `LEP` |
| `МАУ` | `MAU` |
| `МББУ` | `MBBU` |
| `МБГББУ` | `MBĞBBU` |
| `МБДОУ` | `MBDOU` |
| `МБМБУ` | `MBMBU` |
| `МБОУ` | `MBOU` |
| `МБТ` | `MBT` |
| `МБУ` | `MBU` |
| `МВК` | `MVK` |
| `МДН` | `MDN` |
| `МДУ` | `MDU` |
| `МК` | `MK` |
| `МКД` | `MKD` |
| `МКУ` | `MKU` |
| `МКФХ` | `MQFX` |
| `ММВ` | `MMV` |
| `ММПЛ` | `MMPL` |
| `ММЧ` | `MMÇ` |
| `МНПА` | `MNPA` |
| `МНР` | `MNR` |
| `МПВО` | `MPVO` |
| `МРТ` | `MRT` |
| `МСП` | `MSP` |
| `МСРК` | `MSRK` |
| `МСТТ` | `MSTT` |
| `МСХиП` | `MSXiP` |
| `МСЧ` | `MSÇ` |
| `МТЗ` | `MTZ` |
| `МТК` | `MTK` |
| `МТМ` | `MTM` |
| `МТС` | `MTS` |
| `МУ` | `MU` |
| `МУП` | `MUP` |
| `МФЦ` | `MFTS` |
| `МХИ` | `MXİ` |
| `МХО` | `MXO` |
| `МХР` | `MXR` |
| `МЧС` | `MÇS` |
| `НАТО` | `NATO` |
| `НГДУ` | `NGDU` |
| `НДС` | `NDS` |
| `НДФЛ` | `NDFL` |
| `НЗС` | `NZS` |
| `НКВД` | `NKVD` |
| `НКО` | `NKO` |
| `НКТ` | `NKT` |
| `НПО` | `NPO` |
| `НПП` | `NPP` |
| `НТЦ` | `NTTS` |
| `НЭП` | `NEP` |
| `ОАО` | `OAO` |
| `ОБЖ` | `OBJ` |
| `ОВОС` | `OVOS` |
| `ОГИЗ` | `OGİZ` |
| `ОГПУ` | `OGPU` |
| `ОГРН` | `OGRN` |
| `ОГЭ` | `OGE` |
| `ОКБ` | `OKB` |
| `ОКПО` | `OKPO` |
| `ОКУД` | `OKUD` |
| `ОМС` | `OMS` |
| `ОМСУ` | `OMSU` |
| `ОНТ` | `ONT` |
| `ООО` | `OOO` |
| `ПАСЕ` | `PASE` |
| `ПБ` | `PB` |
| `ПВО` | `PVO` |
| `ПВР` | `PVR` |
| `ПВХО` | `PVXO` |
| `ПДК` | `PDK` |
| `ПЖКХ` | `PJKX` |
| `ПК` | `PK` |
| `ПКФ` | `PKF` |
| `ПМР` | `PMR` |
| `ПНД` | `PND` |
| `ППЖ` | `PPJ` |
| `ППН` | `PPN` |
| `ППП` | `PPP` |
| `ППС` | `PPS` |
| `ПСБ` | `PSB` |
| `ПСРЛ` | `PSRL` |
| `ПСЧ` | `PSÇ` |
| `ПТС` | `PTS` |
| `ПТУ` | `PTU` |
| `ПЭК` | `PEK` |
| `РАН` | `RAN` |
| `РАПП` | `RAPP` |
| `РВП` | `RVP` |
| `РГНФ` | `RGNF` |
| `РГТХС` | `RĞTXS` |
| `РДП` | `RDP` |
| `РЖД` | `RJD` |
| `РЗ` | `RZ` |
| `РИИ` | `Rİİ` |
| `РИУ` | `RİU` |
| `РКИ` | `RKİ` |
| `РКК` | `RKK` |
| `РККА` | `RKKA` |
| `РКМ` | `RKM` |
| `РКП` | `RKP` |
| `РКСМ` | `RKSM` |
| `РЛКСМ` | `RLKSM` |
| `РМБ` | `RMB` |
| `РМЗ` | `RMZ` |
| `РМК` | `RMK` |
| `РМЯҮ` | `RMYÜ` |
| `РНКА` | `RNKA` |
| `РОНО` | `RONO` |
| `РПГУ` | `RPGU` |
| `РПЧ` | `RPÇ` |
| `РСДРП` | `RSDRP` |
| `РСФСР` | `RSFSR` |
| `РСЧС` | `RSÇS` |
| `РТ` | `RT` |
| `РТК` | `RTK` |
| `РТР` | `RTR` |
| `РТС` | `RTS` |
| `РУУГ` | `RUUĞ` |
| `РУЭС` | `RUES` |
| `РФ` | `RF` |
| `РФА` | `RFA` |
| `РФПП` | `RFPP` |
| `РҖБ` | `RCB` |
| `РҮХ` | `RÜX` |
| `СБЕР` | `SBER` |
| `СБР` | `SBR` |
| `СБС` | `SBS` |
| `СВО` | `SVO` |
| `СДК` | `SDK` |
| `СЗЗ` | `SZZ` |
| `СИЗ` | `SİZ` |
| `СКБ` | `SKB` |
| `СКПК` | `SKPK` |
| `СМИ` | `SMİ` |
| `СМП` | `SMP` |
| `СМС` | `SMS` |
| `СНГ` | `SNG` |
| `СНИЛС` | `SNİLS` |
| `СНК` | `SNK` |
| `СНТ` | `SNT` |
| `СНиП` | `SNiP` |
| `СОК` | `SOK` |
| `СОУТ` | `SOUT` |
| `СПИД` | `SPİD` |
| `СРН` | `SRN` |
| `ССМ` | `SSM` |
| `ССП` | `SSP` |
| `ССР` | `SSR` |
| `СССР` | `SSSR` |
| `ССҖБ` | `SSCB` |
| `СТО` | `STO` |
| `СТФА` | `STFA` |
| `СХТЗ` | `SXTZ` |
| `СЮКБО` | `SYKBO` |
| `СЯБ` | `SYB` |
| `ТАКШ` | `TAQŞ` |
| `ТАНЕКО` | `TANEKO` |
| `ТАСС` | `TASS` |
| `ТАССР` | `TASSR` |
| `ТБО` | `TBO` |
| `ТБУУГ` | `TBUUĞ` |
| `ТВ` | `TV` |
| `ТВКСХШ` | `TVKSXŞ` |
| `ТДГПУ` | `TDGPU` |
| `ТДИ` | `TDİ` |
| `ТИСБИ` | `TİSBİ` |
| `ТИҮ` | `TİÜ` |
| `ТК` | `TK` |
| `ТКО` | `TKO` |
| `ТКӨМСГАБ` | `TKÖMSĞAB` |
| `ТКХ` | `TKX` |
| `ТМИ` | `TMİ` |
| `ТМС` | `TMS` |
| `ТМШ` | `TMŞ` |
| `ТНВ` | `TNV` |
| `ТНКВД` | `TNKVD` |
| `ТР` | `TR` |
| `ТРЗ` | `TRZ` |
| `ТРК` | `TRK` |
| `ТРП` | `TRP` |
| `ТРС` | `TRS` |
| `ТСЖ` | `TSJ` |
| `ТСЧС` | `TSÇS` |
| `ТТБ` | `TTB` |
| `ТТК` | `TTK` |
| `ТФА` | `TFA` |
| `ТХА` | `TXA` |
| `ТХДЙ` | `TXDY` |
| `ТХК` | `TXK` |
| `ТХС` | `TXS` |
| `ТЭС` | `TES` |
| `ТЭЦ` | `TETS` |
| `ТӘҺСИ` | `TÄHSİ` |
| `УИИ` | `Uİİ` |
| `УМК` | `UMK` |
| `УССР` | `USSR` |
| `УУГ` | `UUĞ` |
| `УФК` | `UFK` |
| `ФА` | `FA` |
| `ФАДН` | `FADN` |
| `ФАП` | `FAP` |
| `ФББП` | `FBBP` |
| `ФБП` | `FBP` |
| `ФГКУ` | `FGKU` |
| `ФГОС` | `FGOS` |
| `ФДББС` | `FDBBS` |
| `ФДБУ` | `FDBU` |
| `ФДК` | `FDK` |
| `ФДКУ` | `FDKU` |
| `ФДМС` | `FDMS` |
| `ФДУП` | `FDUP` |
| `ФЗ` | `FZ` |
| `ФЗО` | `FZO` |
| `ФЗУ` | `FZU` |
| `ФЗӨ` | `FZÖ` |
| `ФИНА` | `FİNA` |
| `ФИО` | `FİO` |
| `ФИФА` | `FİFA` |
| `ФК` | `FK` |
| `ФКЗ` | `FKZ` |
| `ФКУ` | `FKU` |
| `ФМС` | `FMS` |
| `ФПС` | `FPS` |
| `ФРГ` | `FRG` |
| `ФСК` | `FSK` |
| `ФСР` | `FSR` |
| `ФХК` | `FXK` |
| `ФҖБ` | `FCB` |
| `ФҺМБ` | `FHMB` |
| `ХБДР` | `XBDR` |
| `ХВФ` | `XVF` |
| `ХГФ` | `XGF` |
| `ХКС` | `XKS` |
| `ХММ` | `XMM` |
| `ХТФА` | `XTFA` |
| `ЦАГИ` | `TSAGİ` |
| `ЦВР` | `TSVR` |
| `ЦК` | `TSK` |
| `ЦКС` | `TSKS` |
| `ЦОД` | `TSOD` |
| `ЦПК` | `TSPK` |
| `ЦРБ` | `TSRB` |
| `ЦСКА` | `TSSKA` |
| `ЦСУ` | `TSSU` |
| `ЧКП` | `ÇKP` |
| `ЧМР` | `ÇMR` |
| `ЧС` | `ÇS` |
| `ЧТЗ` | `ÇTZ` |
| `ШОС` | `ŞOS` |
| `ШРК` | `ŞRK` |
| `ШУУГ` | `ŞUUĞ` |
| `ЩПС` | `ŞÇPS` |
| `ЭВМ` | `EVM` |
| `ЭКОСОС` | `EKOSOS` |
| `ЭСС` | `ESS` |
| `ЭЭМ` | `EEM` |
| `ЮВЛ` | `YVL` |
| `ЮИМ` | `YİM` |
| `ЯД` | `YD` |
| `ЯЖК` | `YJK` |
| `ЯКТИК` | `YQTİK` |
| `ЯМР` | `YAMR` |
| `ЯЭСБ` | `YÄESB` |
| `военком` | `voyenkom` |
| `военкомат` | `voyenkomat` |
| `вуз` | `vuz` |
| `главк` | `glavk` |
| `горсовет` | `gorsovet` |
| `дзот` | `dzot` |
| `завхоз` | `zavxoz` |
| `загс` | `zags` |
| `исполком` | `ispolkom` |
| `кВ` | `kV` |
| `кВт` | `kVt` |
| `кг` | `kg` |
| `км` | `km` |
| `колхоз` | `kolxoz` |
| `комбриг` | `kombrig` |
| `комсомол` | `komsomol` |
| `м` | `m` |
| `м²` | `m²` |
| `местком` | `mestkom` |
| `мкЗв` | `mkZv` |
| `мкТл` | `mkTl` |
| `млн` | `mln` |
| `млрд` | `mlrd` |
| `мм` | `mm` |
| `нарком` | `narkom` |
| `наркомат` | `narkomat` |
| `нэп` | `nep` |
| `обком` | `obkom` |
| `партком` | `partkom` |
| `парторг` | `partorg` |
| `профсоюз` | `profsoyuz` |
| `райком` | `raykom` |
| `сельпо` | `selʼpo` |
| `сельсовет` | `selʼsovet` |
| `см` | `sm` |
| `совхоз` | `sovxoz` |
| `ҖК` | `CK` |
| `ҖММИ` | `CMMİ` |
| `ҖЧҖ` | `CÇC` |
| `ҖҮО` | `CÜO` |
| `ҖЭҮ` | `CEÜ` |
| `ҖҮФХИ` | `CÜFXİ` |
| `ҮК` | `ÜK` |
| `ҮКК` | `ÜKK` |
| `ҮО` | `ÜO` |
| `ҮЯВ` | `ÜYV` |
| `ӨК` | `ÖK` |

</details>

## Contextual spelling decisions

The examples below come from the original 30 batches, the ten short batches and related comparisons. Where the draft allows more than one reading, the examples show how we chose the training target. Sentence IDs refer to the JSONL records and remain stable when row numbers change.

### Russian wording inside Tatar prose

Identify the smallest phrase whose language is clear. A Russian adjective agreeing with a noun, a bilingual glossary entry, or a separately reproduced address can establish Russian usage. Quotation marks alone are weak evidence. When the evidence is mixed, we use the Tatar reading (§33).

| Evidence in the sentence | Reading in this dataset |
|---|---|
| A Tatar term followed by its Russian equivalent | In `sent_001673`, `характерлаучы функция → xarakterlawçı funksiä` is followed by `характеризующая функция → xarakterizuyuşçaya funktsiya`. Both the consonant after `н` (§37) and the ending change. |
| A mixed name and a complete Russian title | In `sent_036335`, `Духовное собрание мәхкәмәсенең → Duxovnoye sobranie mäxkämäseneñ` uses compact `ie`. The full Russian title `«Духовное собрание магометанского закона»` in `sent_038042` uses `sobraniye`. The same distinction gives `kupets` in `купец второй гильдии` and `kupes` in `купец капиталы` (§37). |
| A Tatar suffix on an institutional term | `Собраниенең → Sobranieneñ`, `Собраниегә → Sobraniegä` and `оппозициянең → oppozitsiäneñ` keep compact `ie` and `iä`. Bare `Собрание → Sobranie` also occurs in running Tatar. |
| A Tatar suffix **outside** a Russian title | In `sent_002363`, `«Собрание законодательства Российской Федерации»да → «Sobraniye zakonodatelʼstva Rossiyskoy Federatsii»da`. The ending `-да` attaches to the complete title. The words inside retain their Russian readings. |
| The same word twice in one sentence | In `sent_024323`, the Russian title *Этнопсихолингвистика и лингвокультурология* ends in `lingvokulʼturologiya`. After `хезмәтендә`, the author resumes Tatar prose and writes the same term as `lingvokulʼturologiä`. [Both occurrences](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/C06-proposals.tsv) |
| A Tatar possessive resembling a Russian adjective | In `sent_021468`, the genitive in `акылның кладовое → aqılnıñ kladovoyı` calls for the possessive of `кладовой`. The next clause confirms the stem in `бу кладовойда`. Reading the last two letters as Russian `-oye` would miss that relationship. |
| The same name in two titles | The Russian adjective in `Литературная Россия → Literaturnaya Rossiya` identifies the language of the newspaper title. The exhibition title `Россия - минем тарихым → Rossiä - minem tarixım` uses Tatar grammar. [Title comparison](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c09) |
| Russian names in Tatar prose | A quoted Russian name can stand alone. We use `Спасение → Spaseniye`, `Просвещение → Prosveşçeniye` and `Мелодия → Melodiya` for the reviewed names. The quoted name `«Россия» → «Rossiya»` covers broadcasters, ensembles and collective farms. The country in running Tatar remains `Rossiä`. |
| Quoted and ordinary uses | The name `Промпартия → Prompartiya` contrasts with `промпартия → prompartiä` in Tatar prose. The reviewed names `Элегия → Elegiya`, `Сардария → Sardariya` and `Полония → Poloniya` take the full ending. We kept `Rapsodiä` and `Yevropa-Aziä` as Tatar readings. [Title decisions](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/README.md#russian-endings-across-the-dataset) |
| Russian forms within a Tatar sentence | The gloss `денежное содержание` gives `soderjaniye` for the noun. The newspaper title `Казанские ведомости` begins with `Kazanskiye`. In `почтовым отправлением → poçtovım otpravleniyem` the words agree in Russian. The gloss in `Мәгънә (значение) → Mäğnä (znaçeniye)` also has a glide. [Russian wording](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/index.md#L79) |
| Mixed phrases with `ц` | An isolated Russian ending does not force `ts`. We use `ценностных ориентирларны → sennostnıx orientirlarnı` in `sent_013040` and `цельной каннан → selʼnoy qannan` in `sent_014203`. These decisions supersede two earlier readings. In similar mixed wording, `целевом → selevom`, `абзацом → abzasom` and `абзаце → abzase` follow the stem rule (§37). In `Шахтинецлар → Şaxtineslar`, the stem ends in `s` before Tatar `-lar`. [Revised examples](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/RC06-applied.json) · [Retained readings](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/RC06-retained.json) |
| Agreement and local context | The Russian budget heading gives `Наименование → Naimenovaniye`. In `sent_016946`, Tatar `ачык` directly modifies `оскорбления → oskorbleniä`. We kept the compact ending even though the parallel Russian text uses a plural. [Mixed phrases](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/index.md#L252) |
| Russian plural endings | Distinguish `-ие` in `Исторические → İstoriçeskiye` and `проживавшие → projivavşiye` from `-ые` in `Строительные → Stroitelʼnıye`. The vowel before `ye` follows the source. |
| Names integrated into Tatar narration | `Великие Луки шәһәрендә → Velikie Luki şähärendä` has compact `ie`. The Russian address has `Верхние Шипки → Verxniye Şipki`. In Tatar prose the given names `Мария → Mariä` and `Евгения → Yevgeniä` keep `iä`. |

A Russian-looking ending can be a Tatar possessive. In three election notices a candidate’s name in the genitive precedes `доверенные → doverennıyı`. The dash introduces a single representative, as in `sent_007631`. Compare `пионер вожатые` for one leader and the Russian plural in the title `Вожатые 2.0`. We also retained compact `Созвездие → Sozvezdie` in the bilingual festival name and `Академия → Akademiä` before `Наук исеменнән`. [Possessives](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/clear.md#c05) · [Institutional names](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/judgment.md#j10)

Language can affect the whole stem. The bilingual school listing in `sent_000485` gives Russian `Шыгырданская → Şıgırdanskaya` with `g` and `k`, alongside Tatar `Шыгырдан → Şığırdan` with `ğ` (§§15–16, 19–20). [Bilingual examples](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/clear.md#c09) · [Institutional terms and Russian endings](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/judgment.md#j06)

### Stem families and printed boundaries

| Case | Scope of the decision |
|---|---|
| One stem, different suffix vowels | All 23 [Әюп occurrences](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/J01-ayup-family.tsv) use the front reading `yü` (§33), including `Әюп → Äyüp`, `Әюпов → Äyüpov` and `Әюпова → Äyüpova`. Even for the same poet we keep both `Әюпнең → Äyüpneñ` and `Әюпның → Äyüpnıñ`. This is a consistency choice across the family. Individual pronunciations remain uncertain. |
| One loan in different fields | For printed `ячейка`, use `yaçeyka` across technical, computing and organizational contexts. This dataset choice for initial я (§33, note 1) supersedes the [earlier reading](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/J13-yacheyka.tsv). A table cell and a party unit both give `ячейкасы → yaçeykası`. Preserve compounds and printed breaks in `Партячейка → Partyaçeyka`, `ячейкалы-дискалы → yaçeykalı-diskalı` and `ячей-каларына → yaçey-kalarına`. The adapted spelling `ячәйкә` has a separate reading, `yäçäykä`. |
| A soft hyphen inside `тья` | Read through a discretionary break when identifying the stem. The four apparent exceptions had a break between `ь` and `я`. The [reviewed legal forms](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/clear.md#c18) follow `статья → statya` throughout, including `статьяның → statyanıñ` and `статьясының → statyasınıñ`. |
| A suffix printed separately | In `34 е → 34 e` the detached letter is a possessive ending. In `«син»ендә → «sin»endä` the ending belongs to the quoted word. Neither boundary introduces an initial `y`. [Detached endings](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/clear.md#c03) |
| A surname or a settlement | In `sent_000696` the addressee is Рожков, so `Рожковка → Rojkovqa` has the Tatar dative after `v`. The final `ка` belongs to the place name in `Демидовка → Demidovka`. [Datives](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/clear.md#c01) |
| Identical consonants at a suffix boundary | In `инсульттан → insulʼtan`, the mark belongs to `л` and §65 reduces the two hard `т` sounds to one. In `ть + т` we retain the marked soft stem consonant and the suffix consonant (§35). [Cluster endings](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/clear.md#c02) · [Soft stems](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/judgment.md#j11) |
| The start of a borrowed component | In `автоцистерна` we treat `цистерна` as a separate stem for §37. All reviewed inflections start with `avtosisterna-`. The same boundary gives `бензоцистернасын → benzosisternasın`. [Compound examples](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c06) · [Compound and suffix decisions](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/judgment.md#j11) |
| Dates with and without a space | Both `11 еннән → 11 ennän` and `11еннән → 11ennän` refer to the eleventh day of a month. Preserve the spacing in each source. [Dates and datives](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/index.md#L24) |
| The meaning of `диван` | A literary collection gives `Диван → Diwan`, including `диваны → diwanı` in the Tatar title of Goethe’s work. In `sent_003826` someone sits on a sofa, giving `диванга → divanğa`. [Literary examples](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/index.md#L540) |

The glide in `тәүфикъ → täwfiq` and `тәүфыйк → täwfıyq` stays the same while the written vowels differ. The ditch noun keeps `k` and `w` in `канаулар → kanawlar` and `канау-траншеялар → kanaw-tranşeyalar`. [Glides and vowel sequences](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/judgment.md#j10)

A written boundary can fall inside a stem. In `sent_012721`, `Республи- касы → Respubli- kası` keeps the break and the `k` of `Республика`. In `йөзеллык → yözyıllıq`, the second stem keeps the reading of `ел` (“year”). The glide in `Ауросоюз → Awrosoyuz` follows `Ауропа → Awropa` and `Аурупа → Awrupa`. [Stem readings](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c04) · [Printed breaks](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c05)

The function of the ending determines the spelling of `-ка`. In an address to the minister, `Кравцовка → Kravtsovqa` marks the recipient. The athlete’s patronymic `Максимовичка → Maksimoviçqa` and the fortress name `Осовецка → Osovetsqa` also take the Tatar dative. In `Острув-Мазовецка → Ostruv-Mazovetska` the final `ка` belongs to the place name. [Datives and name endings](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c01)

In spelling lessons, the sound under discussion can determine the Latin form of an isolated letter. In `sent_010753` the first Я represents a back-vowel reading (`YA`) and the second a front-vowel reading (`YÄ`). The Russian letter list in `sent_012212` gives `я, ю, е → ya, yu, ye`. [Letter names and teaching examples](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/judgment.md#j13)

Two phonetics passages illustrate the role of context (§§19–20). In `sent_019586`, `[к] һәм [къ] → [k] häm [q]` contrasts the two sounds. In `sent_019783`, the author lists sounds described as absent from Russian. There we infer `[к] → [q]` alongside `[ғ] → [ğ]`. [Phonetic labels](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/index.md#L449)

### Names and uncertain pronunciations

- **Shared given names.** Compare `Васил Шәйхразыев → Wasil Şäyxrazıyev` with `Васил Ивановский → Vasil İvanovskiy` (§§30–31). The Belarusian writer is `Вәсил Быков → Väsil Bıkov`. Tatar family contexts support `Альфред → Alfred` in `sent_030108` and `sent_030822`. The reference to Бачурин in `sent_034879` provisionally keeps `Alʼfred`. [Names and evidence](audit/short-v1/decisions.md#j09--given-names-in-context)
- **Place names and common words.** The Afghan capital gives `Кабулда → Kabulda`, while the verb phrase gives `кабул итү → qabul itü`. A village name keeps `Николаевка → Nikolayevka` in `sent_003506`. The surname with a dative ending gives `Николаевка → Nikolayevqa` in `sent_031996`.

An identified person or place helps locate pronunciation evidence. We give particular weight to Tatar Latin usage for the same referent. Where evidence is incomplete, the following choices apply to the reviewed occurrences.

- **Related names and case endings.** The `Нияз → Niaz` reading carries into `Ниязкол → Niazqol`, `Ниязколый → Niazqolıy` and `Ниязкулидан → Niazqulidan`. The surname `Мөбарәков → Möbaräkov` preserves the final `k` of `Мөбарәк`. In `sent_028865`, the recipient is Marshal Жуков. The ending in `Жуковка → Jukovqa` marks the dative. We removed a second dative ending from the source. [Name comparisons](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/J03-applied.json) · [Dative context](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/J04-applied.json)
- **Tatar usage in names.** In Tatar prose, the reviewed Вахитов family uses `Вахитов → Waxitov`, including the district name. We retained `Курманов → Qurmanov`. For the Kazakh city, `Кокчетауда → Kokçetawda` preserves printed `ч` alongside the spelling with `ш` below. [Name comparisons](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/clear.md#c13) · [Kazakh names](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/judgment.md#j03)
- **Competing pronunciations.** Both readings of `комбайнер` have dictionary support. We kept `e` across the family, including both `комбайнерлары → kombaynerları` and `комбайнерларына → kombaynerlarına` in `sent_010126`. A glider gives `планер → planyor`. [Evidence for the loans](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/judgment.md#j09)
- **Omitted ё.** An established `ё` gives `yo` in `Демин → Dyomin` and `o` after `ч` in `Фомичев → Fomiçov` (§36 by analogy). Both readings of маневр have dictionary support. In Мирсәй Әмир’s story title (`sent_005120`) we selected `маневрда → manyovrda`. The title itself prints `е`, and other undotted forms retain `manevr-`. [Evidence for individual readings](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/judgment.md#j05)
- **Place names with omitted ё.** The reviewed village names `Чернышевка → Çernışovka` and `Савгачево → Savgaçovo` both give `o` after `ч` or `ш` (§36 by analogy). The Cyrillic keeps the printed `е`. [Place-name evidence](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/judgment.md#j07)
- **Evidence for individual names.** We use `Флера → Flyora` when independent evidence supports `ё` for the individual, as in `Флера Сафиуллина → Flyora Safiullina` in `sent_014535`. Where the person’s pronunciation could not be established, the written `е` remains, as in `Флера → Flera` in `sent_000429`. [Evidence and retained examples](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c11)
- **Place names.** Kazakh Көкшетау supports both `k` sounds in `Кокшетауда → Kokşetawda`. We keep the printed `о` and the Tatar locative. Likewise `Кувайт → Kuwayt`, `Кувәйт → Kuwäyt` and `Күвәйт → Küwäyt` share initial `K` while preserving the vowel variants. In `sent_004898` the university has `Кувайт` and the encyclopedia has the genitive `Кувәйтнең → Kuwäytneñ`. For `Кәркәүч → Kärkäüç`, evidence for a glide before `ч` was inconclusive. [Place-name evidence](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/clear.md#c12)
- **Personal names.** Tatar Latin usage supports `Памук → Pamuk` for the novelist. The review retained `Акбаш → Aqbaş`, `Албайрак → Albayraq` and provisionally `Коҗакаплан → Qocaqaplan`. The authors’ Turkish spellings alone cannot settle their Tatar readings. Similarly, the reviewed `Валиев → Valiev` and `Вәлиев → Wäliev` retain distinct written forms. [Turkish surnames](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/clear.md#c13) · [Валиев](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/judgment.md#j01-open)
- **Initial е.** We retained `Ерсубай → Yırsubay`, `Ерукай → Yıruqay`, `Енгалычевка → Yınğalıçevqa`, `Енборисов → Yınborisov` and `Енбаев → Yınbayev`. The evidence leaves the choice between `Yı` and `Ye` uncertain. [Place names](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/judgment.md#j02) · [Family names](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/judgment.md#j04)
- **Retained variation.** In `sent_004672`, `Фәүриягә → Fäüriägä` and `Фәүриянең → Fäwriäneñ` refer to the same woman. Both readings were retained. The suffix does not predict the choice of `ü` or `w`. [Review record](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/judgment.md#j01)
- **Place names in different spellings.** The municipal passages give `Елабуга → Yelabuga` alongside the Tatar form `Алабуга → Alabuğa` elsewhere. `Кугеш → Kugeş` and `Күгеш → Kügeş` preserve the written vowel. [Place names](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/index.md#L273)
- **Baltic region and fleet.** Both `Балтык → Baltıq` and `Балтыйк → Baltıyq` keep final `q`. Only the second form has `й → y`. The release incorporates the 18 previously deferred changes across 16 sentences. [Affected occurrences](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/Baltic-applied.json)
- **A surname ending or a place name.** In the trial report, `Бранковка → Brankovqa` attaches the Tatar dative to Бранков. In `Отарка авыл җирлеге` and `Сабакайка авылы`, the final syllable belongs to the settlement name. Those names give `Otarka` and `Sabaqayka`. [Names in context](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/C04-proposals.tsv)
- **Evidence for omitted ё.** In `sent_021648` the conductor’s name Плетнёва supports `Плетнева → Pletnyova`. The identified settlement Левашёво gives `Левашево → Levaşovo` with `o` after `ш`. In `sent_023621` the surname Озеров lacks evidence for `ё`, so the genitive reads `Озеровның → Ozerovnıñ`. [Name and settlement evidence](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/C03-proposals.tsv) · [Surname comparisons](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/J03-proposals.tsv)
- **One place with several printed forms.** The reviewed references to the same village use `k` and `g` throughout and preserve each source vowel. The four spellings are `Күләгәш → Külägäş`, `Күләгаш → Külägaş`, `Куләгәш → Kulägäş` and `Кулегаш → Kulegaş`. [Place comparisons](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/J03-proposals.tsv)
- **Surname stems and endings.** The three references to Суфиян Поварисов use `Powarisov`, including `Поварисовның → Powarisovnıñ`. The personal name Поварис supports stem `w`, while the surname ending keeps `v` (§§30–31). The same distinction appears in `Салаватова → Salawatova`, `Девлекамова → Dewlekamova` and `Девликамовлар → Dewlikamovlar`. In `sent_017006` we retain `Вәлиди → Wälidi` in Tatar prose and `Валиди → Validi` in the bibliography. [Name evidence and limits](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/index.md#L347)

### Historical loans and prayers

For a committee or council, the reviewed variants `һәйьәте`, `һәйәте` and `һәйяте` share `häyʼäte`. Compare `һәйәткә → häyʼätkä` (§35). Printed sequences remain distinct in `Шәүвәл → Şäüwäl`, `тасаувыф → tasauwıf` and `тәсаввыф → täsawwıf`. [Evidence for hamza and glides](audit/short-v1/decisions.md#j04--a-committee-or-council)

In `sent_004766`, both marks in `Люьлюьә → Luʼluʼa` represent hamza (§35). The vowels follow the reviewed reading of this particular name. In the historical word for a draft or proposal, Arabic لائحة locates the hamza between the vowels. All 11 occurrences share the stem `ляихә → läʼixä`, including `ляихәсе → läʼixäse`, `ляихәләремез → läʼixäläremez` and `ляихәләрнең → läʼixälärneñ`. The last form occurs in two passages about draft proposals (`sent_005723` and `sent_012332`). [Personal name](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/judgment.md#j03) · [Historical spellings](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/judgment.md#j10)

In recitation, preserve the written lengths and boundaries around hamza, as in `җәә-ә → cää-ʼä` and `сүү-ә → süü-ʼä`. For ostentation, the stem ends in compact `рия → riä` (§33), giving `риялы → riälı` and `риясыз → riäsız` even with back-vowel suffixes. The distinct stem `риязат → riyazat` has an internal glide. [Prayer and lexical examples](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/judgment.md#j11)

The hamza separates the two vowels in `бинаән → binaʼän` (§35). Historical spellings can omit a sign or use a different one while keeping the same consonant reading, as in `иглан → iğlan` and `мәгьлүм → mäğlüm`. The prayer formula `гәләйһиссәләм → ğäläyhissäläm` keeps its written first vowel. [Learned words and prayers](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c03)

In `sent_019598` both calls use `Хәййә → Xäyyä`. The Arabic حَيَّ supports a doubled `y` without a hamza. The Arabic text stays in place. In the reviewed name `Гаид → Ğaʼid`, the apostrophe represents hamza (§35). [Prayer and name evidence](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/index.md#L211)

### Script confusion and source repairs

Preserve readable OCR noise when the intended consonant remains clear. In `нечка → neçka`, `кирак → kirak` and `шикор → şikor`, context identifies the stems `нечкә`, `кирәк` and `шикәр` (§§19–20). Where a misread letter would teach a misleading pairing, repair both scripts. The fish passage in `sent_030081` now has `саңак → sañaq`. The computer in `sent_000564` retains `санак → sanaq`. One of the [six paired repairs](audit/short-v1/J17-evidence.md), `sent_032208`, is an editorial reconstruction from a parallel Russian text. The exact Tatar wording remains unverified. It adds one word to the extension’s review-time count.

A training pair can preserve a typo, an unusual space or a clipped word when the Latin side accounts for the text as printed. For example, `булганд → bulğand` ends at the same point in both scripts. We left 226 of the last 228 [source questions](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/S-retention.tsv) unchanged. A likely reconstruction of the original sentence alone does not justify a repair.

In the last two cases we changed only a Latin consonant. In `sent_014256`, `мәглүмреченнән → mäğlümreçennän` preserves the join and the `ğ` of `мәгълүм` despite the missing hard sign. In `sent_013454`, the following `кадәр` and the later phrase `5 елга кадәр` support a dative ending in `Заклга → Zaklğa`. The damaged base remains uncertain. [Final readings and comparisons](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/S-final-applied.json)

The role of a symbol can be clearer than its printed shape. Geometry gives `АВ = ВС → AB = BC`. The news agency gives `TACC → TASS`. Century labels give `XYIII, XYII, XIX → XVIII, XVII, XIX`, preserving the unusual order. The Latin project name `VOIGES` stays as printed. A likely typo alone is insufficient reason to rewrite a Latin name. [Symbols and mixed scripts](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/judgment.md#j15)

Batches 1–5 also corrected **nine spans on both sides of five pairs**. For example, the source now reads `И. З.`, `(IV)` and `ФЗО` where extraction had yielded `И. 3.`, `(/V)` and `Ф30`. In `sent_003785`, `b` denotes the compressor’s operating fraction and `ε` the refrigeration coefficient. The definitions in `sent_004899` support `F = IBl sin α`. The scientific notation is an editorial reconstruction. The original typography could not be verified. [Source repairs and evidence](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/source-review.md#s01)

Two other decisions illustrate the limits of repair. In `sent_005112` the grammar lesson retains `к, г, п → q, g, p` despite a mismatch with the following examples. Treat those labels as a source inconsistency. In `sent_004861` unrelated clauses were interleaved and the word order could not be recovered reliably. The record remains in SQLite and is excluded from training. [Retained labels and exclusion](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-1-5/source-review.md#s03)

In batches 6–10 we used the surrounding text to distinguish lookalike letters from symbols. In a [projection formula](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/judgment.md#j17) we read `Р2 → P2` alongside Latin T. The diagram is unavailable, so R remains possible. The table entry `Ү-зыян → Y-zıyan` uses an inferred Latin variable for the amount of damage. The initial letter is a symbol in this table only. [Formula labels](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/judgment.md#j18)

A repair can affect just the Cyrillic field when the target already gives the intended reading. Where extraction damaged both sides, the paired repairs include `6нчы кушымтасының → 6nçı quşımtasınıñ` and `үз-үзеңне → üz-üzeñne`. The [appendix number](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/clear.md#c18) is an editorial inference. In `sent_009524` we joined a detached dative ending in `берләштерүгә → berläşterügä`. The readings `немец` and `Уртак декларациядә` in that passage are tentative editorial reconstructions. The parallel Russian declaration identifies the subject but cannot establish the exact Tatar wording. [Evidence and uncertainty](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/source-review.md#s08)

The two unrelated fragments in `sent_008221` could not be separated reliably. Like `sent_004861`, this record stays in SQLite and is excluded from training. Repairs also produced three exact duplicate pairs. The export keeps the first eligible ID for each pair. The [release record](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/J01-S08-release.json) identifies the affected IDs and the [change log](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-6-10/J01-S08-substitutions.tsv) gives the before and after text.

The same initial `В` can give two readings in one sentence. In `sent_013636` the two names give `В. В. Виноградов → V. V. Vinogradov` and `В. Х. Хаков → W. X. Xaqov`. The latter initial comes from `Вахит → Waxit`. In `sent_012275`, the formula `(A/B) * 100%` identifies the total number of students as the denominator, so its label gives `В → B`. [Initials](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c12) · [Formula and notation](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c15)

In batches 11–15 we kept printed lookalikes when the context established the intended reading. For example, `9 ae эчендә → 9 ayı eçendä` refers to nine months. In the phonetics passage `sent_012760`, the first `[й] → [y]` names a consonant. The later printed `[y]` stands for the vowel `[у]` before `[а]`, so the target has `[u]` (§§5, 33). The exam table uses `H → N` for five difficulty labels because the key expands Cyrillic Н as `нигез`. [Mixed-script words](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c13) · [Phonetic and exam evidence](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/clear.md#c15)

The [verified release for batches 11–15, groups C01–C15](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/C01-C15-release.json) changed 190 occurrences in 164 pairs. Two source repairs restored `хатын-кызларга` and `Мифтахов` while keeping their existing Latin readings. Six repairs affected both fields, giving four instances of `3нче → 3nçe` and two of `(IV) → (IV)` in a passage about carbon dioxide. In `sent_026990`, the reference to part 3 is an editorial inference from parallel wording. All sentence IDs and their order stayed the same. [Exact changes](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/C01-C15-substitutions.tsv)

The [subsequent release](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/OCR-S-final-release.json) applied [1,199 approved changes](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/OCR-S-final-substitutions.tsv) to 823 sentence IDs. The export keeps the earliest eligible ID for each exact pair. It omitted [30 additional duplicates](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-11-15/OCR-S-final-duplicates.tsv), including four of those 823 edited IDs. Of the 29,516 retained pairs, 819 changed and 28,697 matched the previous export byte for byte.

The [batches 16–20 release](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/RC01-RX01-release.json) includes [219 approved edits](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/RC01-RX01-substitutions.tsv) across 195 pairs, including comparisons outside those batches. Of these pairs, 146 changed only in Latin, 11 only in Cyrillic and 38 in both scripts. The export excludes one more record, `sent_018695`, because interleaved newspaper columns separated stems from their endings. The record remains in SQLite. The other 29,320 retained pairs matched the previous export byte for byte.

- **Recoverable boundaries.** In `sent_018168` the source now reads `тәкъдим итәргә → täqdim itärgä` after a misplaced space split the verb. In `sent_025572`, `тәгдим → täğdim` preserves the shorter printed spelling. The phrase about a teacher’s proposed plan supports the consonant heard in `тәгьдим → täğdim`. [Boundaries](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/RC10-applied.json) · [Comparison](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/RX01-applied.json)
- **Digits and letters.** The citations in `sent_014673` and `sent_019737` now have `б.97 → b.97` and `б.95 → b.95`. Published parallels establish the page numbers. Section 91 gives the abbreviation. The final `З. → Z.` in `sent_018126` is inferred from the list of officials. In `sent_020161` the grade number cannot be recovered reliably, so `Янчы → Yançı` remains. [Citation and initial evidence](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/index.md#L519) · [Page 97](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/repeat-16-20/index.md#L547)

The [batches 21–25 release](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/C01-S03-release.json) incorporates [135 approved edits](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/C01-S03-substitutions.tsv), including comparisons and the deferred Baltic spellings. Of 119 changed pairs, 101 changed only in Latin and 18 in both scripts. Another 29,395 pairs matched the preceding release byte for byte. The municipal pay resolution in `sent_021013` contains an unrelated boundary description and a religious passage. The individual words align, but the original clauses cannot be separated reliably. The record stays in SQLite. The exclusion applies only to that ID with the damaged text.

- **Mixed alphabets.** In the tax order number in `sent_022568`, the Latin lookalikes `MMB` represent Cyrillic `ММВ` and give `MMV`. In the service table in `sent_022852`, Greek `ΤΠ` represents Cyrillic `ТП` and gives `TP`. Both sources keep the original characters. [Document identifiers and context](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/C08-proposals.tsv)
- **Visible endings.** In `sent_021084`, the date `15 енә кадәр → 15 enä qadär` retains its spaces. The detached suffix starts with `e`. The same principle gives `еты → etı`, `ең → eñ` and `егә → egä` at three clipped openings. These readings apply only to the reviewed occurrences. [Suffixes](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/J05-applied.json) · [Clipped openings](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/S02-applied.json)
- **Evidence for a repair.** In `sent_021091`, the parallel phrase `тынычлык сөюче барлык халыкларның` in `sent_019057` supports restoring `сноче` to `сөюче → söyüçe`. Later in the same sentence, `ры → rı` preserves a fragment whose stem is unknown. The readings `гүзәл` in the New Year greeting and `Төзелешне` in the expenditure clause are editorial inferences from context. [Repairs and uncertainties](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-21-25/S03-proposals.tsv)

### Final review and export

The [batches 26–30 release](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/C01-J08-release.json) contains 159 approved edits in 154 retained sentences. Of these sentences, 98 changed only in Latin, 31 only in Cyrillic and 25 in both scripts. The remaining 28,687 surviving records match the preceding release byte for byte. Of the 673 omitted rows, one became an exact repeat and 672 were reviewed near duplicates. The omitted `sent_001059` also had an approved edit. Its retained counterpart `sent_007511` has the same corrected `general-adyutantlar` and keeps `астында` intact. [Edits](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/C01-J08-substitutions.tsv) · [Omitted IDs and representatives](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/C01-J08-omissions.tsv)

- **Clipped openings.** In `ендә → endä`, `есторларның → estorlarnıñ` and `ектрон → ektron`, the visible `е` belongs inside a word. We kept the printed fragments and their internal vowel readings. [Clipped openings](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/C01-applied.json)
- **Letters in abbreviations.** In `ЯЖК → YJK`, the passage gives no expansion that would justify changing `Ж` to `Җ`. Where the full phrase `җаваплылыгы чикләнгән җәмгыяте` identified a damaged abbreviation, we restored `ҖЧҖ → CÇC`. Other printed `ЖЧЖ` forms retain `JÇJ`. [Initials](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/C04-applied.json) · [Source repairs](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/review-26-30/J06-applied.json)

The [combined release](audit/short-v1/release.json) retains all 28,841 original IDs and appends all 10,000 short IDs. Relative to the two review baselines, 49 original and 100 short pairs changed only in Latin. Six short pairs changed in both scripts. All remaining 38,686 records matched the combined baseline byte for byte. The [edit ledger](audit/short-v1/release-edits.tsv) records the affected fields and zero-based character offsets. [Spelling decisions and evidence](audit/short-v1/decisions.md)

## Intended uses and limitations

- **Intended uses.** The pairs support training Tatar script converters and evaluating how well they reproduce this dataset’s conventions. Sentence-level exact match and character error rate capture different aspects of performance. Named entities, abbreviations, and punctuation can also be evaluated separately.
- **Coverage.** The sampling favors difficult conversions from digitized written sources. The resulting frequency of rare spellings, historical vocabulary, and loanwords can differ from their frequency in ordinary Tatar text. The export can retain mixed-language passages, OCR noise, and names or other details present in the published documents.
- **Evaluation and overlap.** The original collection has [380 deliberately retained near matches](https://github.com/tagay1n/zamanalif-train-dataset-cooking/blob/62339dbbb03908eee4e32a49a1daf58f064a2b17/audit/occurrence_review/near-duplicates-after-J08/auto-retained.tsv). The extension adds 24 close whole-sentence comparisons and 91 cases where a short text occurs within another passage. No two released rows have identical Cyrillic sources or identical Latin targets before normalization. Keep related examples together when creating evaluation splits. A document-level holdout is preferable where provenance is available. The released sentence IDs alone cannot establish one.
- **Alternative readings.** Each row supplies one resolved target. Other spellings may be appropriate under a different convention, particularly for names, hamza, and quoted Russian. Exact match measures agreement with this dataset’s choices.
- **Conversion direction.** Some source distinctions merge in Latin. For example, `Плётцензее`, `Плетцензее`, and `Плецензее` all give `Plyotsenzeye`. Reverse conversion therefore cannot always recover the original spelling.

## Source attribution and licensing

This dataset is released under the MIT License. Its Cyrillic source material comes from Yasalma’s *Structured Tatar Documents in Markdown Format*, which also uses MIT. Redistribution of substantial portions of the upstream material must preserve the upstream copyright and permission notices. [Upstream license and citation](https://huggingface.co/datasets/yasalma/tt-structured-content#license)

## Citation

```bibtex
@misc{yasalma2026zamanalif,
  author       = {{Yasalma}},
  title        = {Tatar Cyrillic to Zamanalif},
  year         = {2026},
  howpublished = {Hugging Face dataset},
  url          = {https://huggingface.co/datasets/yasalma/tt-cyrillic-to-latin-zamanalif}
}
```

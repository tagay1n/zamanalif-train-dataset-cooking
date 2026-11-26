---
language:
  - tt
tags:
  - transliteration
---

# Tatar Cyrillic to Zamanalif

This dataset pairs Tatar sentences in Cyrillic with their Zamanalif Latin transliterations.

We update this dataset card as we find and correct inconsistencies or mistakes in the dataset and its conversion rules.

## Conversion rules

Our primary conversion reference is the July 2000 orthography draft included in the same PDF as Tatarstan’s 1999 law on restoring the Latin-based Tatar alphabet (No. 2352). The section numbers below refer to that draft. [Reference PDF](<docs/Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>)

- **Alphabet and word context.** Regular mappings include `ә → ä`, `ө → ö`, `ү → ü`, `җ → c`, `ң → ñ`, and `һ → h`. Vowel harmony and word origin guide mappings such as `күл → kül`, `кул → qul`, `вак → waq`, and `вагон → vagon` (§§19–20, 30–31).
- **Native vowels and hamza.** We write `җырлау → cırlaw` and `баруы → baruı`. A modifier apostrophe marks reviewed hamza, as in `Коръән → Qorʼän` (§§31, 35 and the economy principle).
- **Paper word family.** We follow the draft’s `qäğäz` stem across inflections, compounds, and reviewed source variants, such as `кәгазь → qäğäz`, `кәгазьләрдә → qäğäzlärdä`, and `Қәгазь → Qäğäz` (§20).
- **The `фигыль` stem.** We use the draft’s `fiğel` to reflect the pronounced `e` in the second syllable, including `фигыле → fiğele` and `холык-фигыль → xolıq-fiğel` (§7).
- **The `шигырь` stem.** We use the draft’s `şiğer` to reflect the pronounced `e` in the second syllable, including `шигыре → şiğere` and `шигырьләр → şiğerlär` (§§8, 39).
- **The `мәшгуль` stem.** We follow the draft’s `mäşğül`, including `мәшгульлек → mäşğüllek` and `үзмәшгуль → üzmäşğül` (§16).
- **Stems ending in `-ия`.** We follow the draft’s `-iä`, including in country names and before written endings. Examples include `Россия → Rossiä`, `академиясе → akademiäse`, and `позиция → pozitsiä`. The `ya` in `Таня → Tanya` follows a consonant (§33).

### Departures from the reference

- **Explicit `y` in `ие`.** We consistently write the glide in eligible sequences, as in `тиеш → tiyeş`. The draft uses `tieş` (§33 and the economy principle).
- **Predictable loanword mappings.** We generally use `ts` for `ц` across positions, as in `цирк → tsirk` (draft `sirk`, §37). We preserve the source distinction between `ы → ı` and `ый → ıy`, as in `музыка → muzıka` (draft `muzıyka`, §33) and `сыйр → sıyr`.
- **Preserving source vowels.** We keep source vowel patterns in examples such as `сәлам → sälam` and `сентябрь → sentyabrʼ`. This keeps the target close to the input where the draft proposes vowel-harmony restoration or different month spellings (`säläm`, `sentäbr`, §§39–40).

## Source preservation

By default, the Latin target preserves the punctuation, whitespace, and letter case of the reviewed Cyrillic source, including joined words and mixed case. For example, `иде.Сөекле → ide.Söyekle` preserves the period and the join. Ordinary typos remain as source noise. We made targeted source repairs where OCR artifacts or mixed-script symbols could give misleading training pairs.

## Deliberate conversion decisions

### Cyrillic `е` and `ё`

- **In words**, we use `e`, `ye`, or `yı` according to position, nearby vowels, and word origin to reflect pronunciation. Examples include `белем → belem`, `егет → yeget`, and `ел → yıl`.
- **For eligible vowel sequences**, we write the glide explicitly for consistency. Preferred spellings include `тиеш → tiyeş` and `проект → proyekt`. [Personal names](#personal-names-and-surnames) document reviewed surname spellings.
- **In Russian loans**, we write `ё` as `yo`, as in `шофёр → şofyor` (§33). During review, we also use `yo` when the source writes `е` for a known `ё` reading. Examples include `зачет → zaçyot`, `актер → aktyor`, `учетка → uçyotka`, and `заем → zayom`.
- **In reviewed administrative initialisms**, we render initial `Е` as `E` and keep the same uppercase stem across inflected forms so the identifier stays recognizable. Examples include `ЕГРИПка → EGRIPqa` and `ЕГРП-да → EGRP-da`. [Tatarstan correspondence table](https://tatarstan.ru/file/laws/laws/laws_59062.pdf) · [Tax service data formats](https://www.nalog.gov.ru/rn77/service/egrip2/egrip_vzayim/)

Covered abbreviations are `ЕГИССО → EGISSO`, `ЕГИСТ → EGIST`, `ЕГРИП → EGRIP`, `ЕГРН → EGRN`, `ЕГРП → EGRP`, `ЕГРЮЛ → EGRUL`, and `ЕПГУ → EPGU`.

### Cyrillic `ц` in abbreviations

We write `TS` for `Ц` in an uppercase abbreviation stem and preserve that casing when a lowercase suffix follows, as in `МФЦга → MFTSğa` and `ЦКлары → TSKları`. This keeps the stem consistent across forms and follows the convention of capitalizing both letters of a digraph in an all-uppercase word. [Tatar romanization table](https://geonames.nga.mil/geonames/GNSSearch/GNSDocs/romanization/TABLE_OF_CORRESPONDENCES_FOR_TATAR.pdf) · [GOST §5.3.4](https://meganorm.ru/mega_doc/norm/gost-r_gosudarstvennyj-standart/16/gost_r_7_0_34-2014_natsionalnyy_standart_rossiyskoy.html)

Covered abbreviations are `МФЦ → MFTS`, `ТЭЦ → TETS`, `ЦК → TSK`, `ЦКС → TSKS`, `ЦВР → TSVR`, and the abbreviation stems in `ЦНИИгеолнеруд → TSNİİgeolnerud` and `ТатЦИК → TatTSİK`.

### Doubled Cyrillic `ц`

We keep both letters of a consecutive `цц` in the source and transliterate the pair as a single `ts`. Examples include `пицца → pitsa`, `Гоцци → Gotsi`, `Ниццада → Nitsada`, and the retained typo `инвестицция → investitsiya`.

### Cyrillic `я` and `ю` in abbreviations

We capitalize both letters of `YA` and `YU` in uppercase abbreviation stems. This keeps the abbreviated part recognizable within company names and across inflected forms. The reviewed forms are `КамгэсЗЯБ → KamgesZYAB`, `ЯАЖнең → YAAJneñ`, `ЯАҖнә → YAACnä`, and `ЮМРның → YUMRnıñ`.

### Tatar initialisms

We use the Tatar name and context to choose Zamanalif letters. We keep the initialism recognizable by preserving its case and spelling when a suffix is attached. For example, `КДУ` (Казан дәүләт университеты) becomes `QDU`, with `КДУда → QDUda` and `КДУның → QDUnıñ`. Other examples include `КФҮ → KFÜ`, `КФҮнең → KFÜneñ`, and `ҖЧҖ → CÇC`. In the mixed-case `АШТhТҮИ → AŞThTÜİ`, we keep the lowercase `h` that represents `һәм` (“and”).

### Official Latin acronyms

We use the organization’s official Latin acronym in `ЮНЕСКО → UNESCO` and preserve the same stem when a Tatar suffix is attached, as in `ЮНЕСКОның → UNESCOnıñ`. This keeps the organization recognizable across scripts. [UNESCO’s official acronym](https://whc.unesco.org/document/105734)

### Personal names and surnames

- We choose the spelling using the name’s linguistic origin and context. Examples include `Мәрьям → Märyäm`, `Кави → Qawi`, `Галәветдинов → Ğaläwetdinov`, and `Егоров → Yegorov`.
- We keep the reviewed vowel sequence in each surname. Both `-iev` and `-iyev` occur, as in `Нуриев → Nuriev` and `Кавиев → Qawiyev`.
- We carry the reviewed surname stem into feminine, inflected, and compound forms where we have established the relationship. For example, `Галиев → Ğaliyev`, `Галиева → Ğaliyeva`, `Галиевләр → Ğaliyevlär`, and `Идрисов-Галиев → İdrisov-Ğaliyev` retain the same `Ğaliyev` stem, including `v` before the Tatar ending.

### Brand and event casing

- `ЕлАЗ → ElAZ` uses the factory’s attested Latin letters and follows the mixed case of the Cyrillic source. [Factory’s English catalogue](https://www.elaz.ru/doc/ELAZ_BL_EN.pdf)
- `Бикафест → Bikafest` follows the festival name’s casing as printed in the source.

### Units and scientific notation

We carry over the source casing and separators in reviewed unit spellings, as in `кВт → kVt`, `кВт·с → kVt·s`, and `мкТл → mkTl`. This keeps the transliteration close to the printed source. Two Cyrillic `рН` occurrences were repaired to their visually identical Latin `pH` in the source and copied verbatim into the target.

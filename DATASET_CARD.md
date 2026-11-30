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

The corpus contains many loanwords from Russian, Arabic, and Persian. These made annotation more challenging because choosing the Zamanalif spelling often required checking pronunciation, vowel harmony, and how the word is used in context.

- **Alphabet and word context.** Regular mappings include `ә → ä`, `ө → ö`, `ү → ü`, `җ → c`, `ң → ñ`, and `һ → h`. Vowel harmony and word origin guide mappings such as `күл → kül`, `кул → qul`, `вак → waq`, and `вагон → vagon` (§§19–20, 30–31).
- **Native vowels and hamza.** We write `җырлау → cırlaw` and `баруы → baruı`. Tatar verbal nouns keep `w` through inflection after a borrowed `-ция` stem, as in `реставрацияләүгә → restavratsiäläwgä` and `аккредитацияләве → akkreditatsiäläwe`. A modifier apostrophe marks reviewed hamza, as in `Коръән → Qorʼän` (§§31, 35 and the economy principle).
- **Paper word family.** We follow the draft’s `qäğäz` stem across inflections, compounds, and reviewed source variants, such as `кәгазь → qäğäz`, `кәгазьләрдә → qäğäzlärdä`, and `Қәгазь → Qäğäz` (§20).
- **The `фигыль` stem.** We use the draft’s `fiğel` to reflect the pronounced `e` in the second syllable, including `фигыле → fiğele` and `холык-фигыль → xolıq-fiğel` (§7).
- **The `шигырь` stem.** We use the draft’s `şiğer` to reflect the pronounced `e` in the second syllable, including `шигыре → şiğere` and `шигырьләр → şiğerlär` (§§8, 39).
- **The `мәшгуль` stem.** We follow the draft’s `mäşğül`, including `мәшгульлек → mäşğüllek` and `үзмәшгуль → üzmäşğül` (§16).
- **Compound adverb.** We write `берьюлы → beryulı` as in §51, keeping the `yu` of `юлы → yulı`. [Dictionary example](https://speak.tatar/en/dict/word/tat/saygak-iii/examples/literature/)

### Cyrillic `ие`

**Write `ие → ie`.** We replaced the earlier `iye` convention with §33 of the draft. It lets `i` carry the glide in the spelling, so a word can still be read with a glide, as in `задание → zadanie`. The rule applies across native words, loans, and names and carries through inflections and compounds.

| Context | Examples |
|---|---|
| Words and Tatar endings | `тиеш → tieş`, `учреждение → uçrejdenie`, `заданиеләрен → zadanielären`, `задание-графигын → zadanie-grafigın` |
| Names and patronymics | `Вәлиев → Wäliev`, `Галиевләр → Ğalievlär`, `Нургалиевич → Nurğalieviç`, `Киевка → Kievqa` |
| Alongside compact `ия → iä` | `предприятие → predpriätie`, `мероприятиеләр → meropriätielär` |

Keep a written `й` as `y`, as in `бийе → biye` and `Гыйльмиев → Ğıylmiev`. The separate `ое` in `проект → proyekt` keeps its reviewed glide. For written `е` read as `ё`, we use `yo`, as in `приемник → priyomnik`, `приемникта → priyomnikta`, and `приемникка → priyomnikqa`. The targeted mixed-script repair `Мəhдиев → Мәһдиев` gives `Mähdiev`. [Reviewed surname spellings](#personal-names-and-surnames)

The corpus audit checked 9,352 occurrences with the default policy and with the legacy `E_GLIDE=plain` override. Of these, 9,348 use `ie`, and four use the reviewed `yo` reading. All passed the token-level checks.

### Cyrillic `ия` in Tatar and Russian text

Use **`-iä` by default at the end of a Tatar stem**. This corpus convention draws on §33 and the draft’s economy principle, which omit the written glide between `i` and `ä`. Apply it to Tatar words, including loans and names, and keep it before Tatar endings. Examples include `орфография → orfografiä`, `Россия → Rossiä`, `академиясе → akademiäse`, and `модернизацияләү → modernizatsiäläw`.

Use **`-iya` only when the local context is clearly Russian**, such as a Russian passage, phrase, title, or explicit gloss. This dataset convention preserves the Russian reading of material embedded in Tatar sentences. Judge the language from the surrounding words or from the function of the text as a Russian gloss. In mixed or unclear context, use the Tatar default even when the isolated word looks like a Russian inflection.

| Source context | Zamanalif | Reason |
|---|---|---|
| `сельского поселения` | `selʼskogo poseleniya` | Russian phrase |
| `бүлмәләр (помещения)` | `bülmälär (pomeşçeniya)` | Explicit Russian gloss inside Tatar text |
| `Поселения буенча` | `Poseleniä buyınça` | An isolated Russian-looking form in a Tatar phrase |
| `мөлкәте Поселения (гарант) милкендә` | `mölkäte Poseleniä (garant) milkendä` | Mixed legal text with a Tatar phrase around the word |

We also keep internal `iya` in the reviewed Russian title fragment `…и его влиянии…`, giving `влиянии → vliyanii`.

We keep `Полония → Poloniä` in a Tatar passage referring to the Polish newspaper *Polonia*. The Cyrillic title in that passage follows the Tatar `-iä` rule. [Archived issue of 25 April 1935](https://sbc.org.pl/Content/61145/PDF/61145.pdf)

§33 broadly says to write `ä` when `я` follows `и` and includes the internal example `ияк → iäk`. §39 explicitly gives `әдәбият → ädäbiyat` among loans that keep mixed vowel harmony. This tension made internal `ия` difficult to annotate consistently, especially in loanwords and names. During review we used explicit spellings in the draft and earlier corpus decisions to settle each stem, then carried the chosen spelling through its forms. For `әдәбият` we followed §39, including `тел-әдәбият → tel-ädäbiyat` and `әдәбияты → ädäbiyatı`.

- **Longer Russian case endings.** In reviewed Russian plural forms with `-иям`, `-иях`, and `-иями`, we retain `ya` in the identifiable Russian ending, including when the form is embedded in Tatar text. Examples include `преданиям → predaniyam`, `отличиях → otliçiyax`, and `приложениями → prilojeniyami`. Tatar `иям → iäm` and `ияме → iäme` keep the Tatar stem `iä`.
- **Stem boundaries.** The `-iä` rule follows the stem across clear source breaks, as in `энциклопе- дияләргә → ensiklope- diälärgä`. It applies when `-ия` closes the stem. The name `Даниял → Daniyäl` keeps its internal `iyä`. In `Таня → Tanya`, `я` follows a consonant and is written `ya` (§33).
- **Internal `ия` in `предприятие` and `мероприятие`.** The draft's spelling gives `предприятие → predpriätie` and `предприятиесе → predpriätiese`. We apply both its internal `iä` and its compact `ie` to related words, as in `мероприятие → meropriätie` and `мероприятиеләр → meropriätielär`.
- **Internal `ия` in `крәстиян`.** The adapted Tatar stem uses compact `iä`, as in `крәстиян → krästiän`, `крәстияннәргә → krästiännärgä`, and `эшче-крәстиян → eşçe-krästiän`. [TATARICA usage](https://tatarica.org/tat/razdely/istoriya/novoe-vremya/krestyanstvo)
- **Internal `ия` in `нәшрият`.** We follow the draft’s `Näşriät` example in §77 and use `näşriät` across the stem’s forms, as in `нәшрияты → näşriätı` and `редакция-нәшрият → redaksiä-näşriät`.
- **Internal `ия` in `ияк`.** We follow §33’s `ияк → iäk` and keep compact `iä` in inflected forms such as `иягенә → iägenä` and `иякләре → iäkläre`.
- **Internal `ия` in `иярчен`.** We extend the draft’s §33 pattern to `иярчен → iärçen` across its senses, as in `ясалма иярчен → yasalma iärçen`, `иярчен кисәк → iärçen kisäk`, and `иярченнәре → iärçennäre`.
- **Internal `ия` in `ияр` and related verbs.** We apply the draft’s §33 pattern to the noun `ияр → iär` (“saddle”) and to verbs such as `иярү → iärü` (“to follow”), `ияртү → iärtü`, and `иярләү → iärläw`. Both `iär` and `iärü` appear in the Tatar–Turkish dictionary. [Tatar–Turkish dictionary](https://www.scribd.com/document/957880173/1603-Tatarca-Turkce-Sozluk-238s)
- **Internal `ия` in `рухият`.** We follow §39’s `ruxiät` in the common word, its inflections such as `рухиятенә → ruxiätenä`, and the capitalized name `Рухият → Ruxiät`.
- **Internal `ия` in `мәдәният`.** We follow the draft’s `mädäniät` (§§76, 84), including inflected and joined forms such as `мәдәнияте → mädäniäte`, `мәдәниятара → mädäniätara`, and `социаль-мәдәният → sotsialʼ-mädäniät`.
- **Internal `ия` in `әһәмият`.** The Tatar loanword dictionary records `ähämiät`. We keep this compact stem across its forms, including `әһәмиятле → ähämiätle` and `әһәмияткә → ähämiätkä`. [Tatar loanword dictionary](https://www.academia.edu/32822368/%D0%A1%D0%BB_%D0%98%D0%9E%D0%A1%D0%A2%D0%AF)
- **Internal `ия` in `хакимият`.** We use `xakimiät`, attested in Azatlıq’s Latin-script reporting, across inflections and compounds such as `хакимиятнең → xakimiätneñ` and `бизнес-хакимият → biznes-xakimiät`. [Azatlıq example](https://www.azatliq.org/a/741838.html)
- **Internal `ия` in `иминият`.** We use the compact insurance stem `iminiät` attested in Azatlıq, including in `пенсия иминияте → pensiä iminiäte` and `иминиятләштерү → iminiätläşterü`. [Azatlıq example](https://www.azatliq.org/a/810481.html)
- **Internal `ия` in `шигърият`.** We use `şiğriät` as in the Institute of the Estonian Language’s Tatar conversion table and Azatlıq’s Latin-script reporting. Its inflections keep the same stem, as in `шигърияте → şiğriäte` and `шигъриятькә → şiğriätkä`. [Conversion table](https://eki.ee/teatmik/tatari-vastavustabel/) · [Azatlıq example](https://www.azatliq.org/a/746172.html)
- **Internal `ия` in `әкият`.** We follow §79’s `äkiät` and keep the same stem in forms such as `әкиятләрдә → äkiätlärdä` and `әкияти-мифологик → äkiäti-mifologik`.
- **Internal `ия` in `диярлек`.** We use the draft’s `diärlek` (§38), as in `бер үк вакытта диярлек → ber ük waqıtta diärlek`.
- **Forms of `дию` (“to say”).** We follow the draft’s §33 pattern in the reviewed verb forms `дия → diä`, `дияргә → diärgä`, `диярсең → diärseñ`, and `дия-дия → diä-diä`. This agrees with the draft’s spelling of `диярлек`.
- **Internal `ия` in `ияртем`.** We follow §55’s `iärtemnäre` and keep the same stem in forms such as `ияртемнәрен → iärtemnären`.
- **The `кияргә` verb.** We follow §60’s `kiärgä` and extend compact `iä` to the reviewed forms `кия → kiä`, `киям → kiäm`, `киясең → kiäseñ`, and `кияләр → kiälär`.
- **Internal `ия` in `кияү`.** We follow the Institute of the Estonian Language’s `кияү → kiäw` and carry that stem through forms written with `ү` or `в`, including `кияүгә → kiäwgä`, `кияве → kiäwe`, and the historical `киявемез → kiäwemez`. [Conversion table](https://eki.ee/teatmik/tatari-vastavustabel/)
- **Internal `ия` in `ният`.** We use `niät` for the noun meaning “intention” and its derivatives, as in `нияте → niäte` and `ниятләнгән → niätlängän`. [Turkology proceedings, p. 234](https://turkicstudies.ru/wp-content/uploads/2016/09/Turkolog_2016.pdf)
- **Internal `ия` in `көллият`.** We use `kölliät` for the Tatar word for a college, including in institution names such as `Казан педагогика көллияте → Qazan pedagogika kölliäte` and inflections such as `көллиятеннән → kölliätennän`. [Kazan Federal University study](https://dspace.kpfu.ru/xmlui/bitstream/handle/net/105901/ISLAM.pdf?sequence=1)
- **Internal `ия` in `җөмһүрият`.** We use the dictionary’s compact `cömhüriät` across inflections such as `Җөмһүриятебез → Cömhüriätebez` and `Җөмһүриятында → Cömhüriätında`. The written stem variants convert as `җөмһурият → cömhuriät` and `Жөмһүриятебез → Jömhüriätebez`. [Tatar–Turkish dictionary](https://www.scribd.com/document/957880173/1603-Tatarca-Turkce-Sozluk-238s)
- **Historical `Коръәнияи`.** We keep `Коръәнияи → Qorʼäniäi`, using the same compact stem as `коръәниядән → qorʼäniädän` and preserving the final written `и`.
- **Other historical forms.** We carry compact `iä` through the written endings, as in `Җәгърәфияи → Cäğräfiäi`, `малияи → maliäi`, and `гомумиямез → ğomumiämez`. The same treatment applies to historical vocabulary such as `маһияте → mahiäte`, `голүвияте → ğolüwiäte`, and `васиятләрен → wasiätlären`.
- **Other reviewed common words in `-ият` and `-иять`.** We apply §33’s compact `iä` across the reviewed families and keep their written vowels and inflections. Examples include `мохтарият → moxtariät`, `мөхтәрияте → möxtäriäte`, `хосусиятле → xosusiätle`, `фәгалиятькә → fäğaliätkä`, and `мил-лият → mil-liät`. Azatlıq attests compact spellings such as `moxtariät`. [Azatlıq example](https://www.azatliq.org/a/747242.html)
- **Other reviewed inflections and variants.** We use compact `iä` in forms such as `тияр-тимәс → tiär-timäs`, `иямез → iämez`, and `тәрбияханә → tärbiäxanä`, following §§33 and 39. We keep source spellings in forms such as `бирмиячәкләр → birmiäçäklär`, `хәкимият → xäkimiät`, and `әһмияткә → ähmiätkä`.
- **Other reviewed loanword stems.** We use the compact spelling in `ихтияҗ → ixtiäc` and `ихтияр → ixtiär`, as recorded in the Tatar–Turkish dictionary. The same treatment gives `зиярат → ziärat`, `зиярәт → ziärät`, `риязат → riäzat`, and `хәрфиян → xärfiän`. In `риязият → riäziät`, both written sequences use `iä`. [Tatar–Turkish dictionary](https://www.scribd.com/document/957880173/1603-Tatarca-Turkce-Sozluk-238s)
- **Historical `имтияз`.** We follow the historical dictionary’s compact `ia` and back vowel in `имтиязлы → imtiazlı` and `имтиязларыннан → imtiazlarınnan`. [Historical Tatar dictionary](https://wikisource.org/wiki/Керәшеннәргә_татар-гарәп_сүзләрен_аңлатыр_өчен_сүзлек)
- **Back `a` in `бадиян` and `Һәфтияк`.** We use compact `ia` in `бадиян → badian` and `Һәфтияк → Häftiak`, reflecting the back vowel in Persian `bādiyān` and `haft-yak`. [Study of Tatar weaving terms](https://journals.rcsi.science/2619-1636/article/view/455578) · [Study of Tatar Qur’an translations](https://books.openbookpublishers.com/10.11647/obp.0444.pdf)
- **`биядик → biyadik` in a quoted Arabic prayer.** We keep the consonantal `y` and back `a` from Arabic `بِيَدِكَ` (*biyadika*, “in Your hand”). The Latin form preserves the token’s written ending. [Arabic prayer source](https://sunna.alifta.gov.sa/BookToc/ViewMatnPage?MainID=154728)
- **Written variant `хиянәт`.** We keep the source’s `и` and use compact `iä`, as in `хиянәт → xiänät` and `хиянәтчел → xiänätçel`. The variant is attested in writing closer to everyday speech. [Tatar orthography article](https://magarif.tatar/news/headlines/vasyyat-vasiyat-elle-vesiyatme)
- **Rare written forms.** We use compact `iä` in `рәүҗият → räwciät`, `әл-Һияни → äl-Hiäni`, `сәляхиятләре → säläxiätläre`, and `Гыйкиятуллин → Ğıykiätullin`, following the spelling in each source.
- **Internal `ия` in `приямкалар`.** In the façade term `приямкалар → priyamkalar`, we keep `ya` and `k` in the Russian stem `приямк-` and preserve the Tatar plural `-лар`. [Russian fire-service usage](https://digital.mchs.gov.ru/fgpn/declaration/05-08-2025-018847/pdf)
- **Compact `ia` with a back vowel.** We write `макияж → makiaj` and the repeated sound imitation `мияу-мияу → miaw-miaw`. In these reviewed forms, we omit the written glide and keep `a` as the second vowel. In `miaw-miaw`, each repetition keeps its final `w` and the source hyphen separates them.

### Departures from the reference

- **Preserving `ы` and `ый`.** We write `ы → ı` and `ый → ıy` regardless of word origin. This keeps the written `й` visible and preserves source variants such as `кагыйдәләрен → qağıydälären` and `кагидәләрен → qağidälären`. It also gives `музыка → muzıka`, `гыйльми → ğıylmi`, and `Гыйльмиев → Ğıylmiev`. The draft gives `muzıyka` and `Ğilmiev` in §33 and `qağidä` and `ğilmi` in §39.
- **The `шагыйрь` family.** We use `şağıyr` (draft `şağir`, §39) to retain the written `ый` and keep the stem recognizable across forms. Examples include `шагыйрьнең → şağıyrneñ`, `шагыйрә → şağıyrä`, `шагыйрь-шагыйрәләр → şağıyr-şağıyrälär`, and `Шагыйрьҗан → Şağıyrcan`.
- **Preserving source vowels.** We keep the vowel pattern written in the source, as in `сәлам → sälam` (draft `säläm`, §39).
- **Month names.** We use the general transliteration rules so dates preserve written variants, soft signs, and suffixes. Examples include `гыйнвар → ğıynwar`, `январь → yanvarʼ`, `июнь → iyunʼ`, and `сентябрь → sentyabrʼ` with `сентябрендә → sentyabrendä`. §40 of the draft gives adapted forms such as `ğinwar`, `iyün`, and `sentäbr`.
- **`ниһаять → nihayät`.** We keep the mixed vowels `a` and `ä` in the dictionary spelling. [Tatar explanatory dictionary](https://speak.tatar/ru/dict/tat-tat/nihayat-i/)

## Source preservation

By default, the Latin target preserves the punctuation, whitespace, and letter case of the reviewed Cyrillic source, including joined words and mixed case. For example, `иде.Сөекле → ide.Söyekle` preserves the period and the join. Ordinary typos remain as source noise. We made targeted source repairs where OCR artifacts or mixed-script symbols could give misleading training pairs.

We preserve written suffix boundaries in `съездда → syezdda` and retain the source separator in `2нче → 2nçe`, `2-нче → 2-nçe`, and `2 нче → 2 nçe`. The draft gives `syezda` and prescribes the hyphen in `2-nçe` (§§58, 65, 69).

We keep the draft’s double `l` in `металл → metall` (§97). The Latin forms preserve the number of written `л`s in `металлар → metallar` and `металллы → metalllı`. §65 gives `metallı` for the latter suffix boundary.

In reviewed country names, the stem keeps `-iä` with the ending or join as written. For example, `Венгрияден → Vengriäden` preserves `-ден`, `Италияд → İtaliäd` preserves the truncated ending, and `Россияһәм → Rossiähäm` preserves the join.

In the retained typo `ассоцияциясе → assotsiyatsiäse`, the first written `ия` becomes `iya` and the second closes the stem and becomes `iä`.

Reviewed stems keep their spelling across printed breaks, as in `хаки- мият → xaki- miät` and `әдә-бияттыр → ädä-biyattır`. We apply the draft’s `ädäbiyat` pattern to `одабияты → odabiyatı`, preserving the source vowels elsewhere. The mixed-script source `əhəмияте` is retained and read as `ähämiäte` in the Latin export.

## Deliberate conversion decisions

### Cyrillic `е` and `ё`

- **In words**, we use `e`, `ye`, or `yı` according to position, nearby vowels, and word origin to reflect pronunciation. Examples include `белем → belem`, `егет → yeget`, and `ел → yıl`.
- **In Russian loans**, we write `ё` as `yo`, as in `шофёр → şofyor` (§33). During review, we also use `yo` when the source writes `е` for a known `ё` reading. Examples include `зачет → zaçyot`, `актер → aktyor`, `учетка → uçyotka`, and `заем → zayom`.
- **In reviewed administrative initialisms**, we render initial `Е` as `E` and keep the same uppercase stem across inflected forms so the identifier stays recognizable. Examples include `ЕГРИПка → EGRIPqa` and `ЕГРП-да → EGRP-da`. [Tatarstan correspondence table](https://tatarstan.ru/file/laws/laws/laws_59062.pdf) · [Tax service data formats](https://www.nalog.gov.ru/rn77/service/egrip2/egrip_vzayim/)

Covered abbreviations are `ЕГИССО → EGISSO`, `ЕГИСТ → EGIST`, `ЕГРИП → EGRIP`, `ЕГРН → EGRN`, `ЕГРП → EGRP`, `ЕГРЮЛ → EGRUL`, and `ЕПГУ → EPGU`.

### Soft signs in Russian loans and borrowed names

We write `ь → ʼ` by default. The draft uses the apostrophe selectively (§35). Our broader rule preserves the written soft sign across positions and inflections, as in `автомобиль → avtomobilʼ`, `автомобильләр → avtomobilʼlär`, `Нью-Йорк → Nʼyu-York`, and `пьеса → pʼyesa`. Some reviewed surnames omit the sign, as in `Гыйльмиев → Ğıylmiev`. [Reviewed surnames](#personal-names-and-surnames)

### Cyrillic `ц` in loanwords

We use §37 of the orthography draft as the basis for reviewed Tatar loans. It gives `s` at the beginning and end of a word and after a consonant, and `ts` between vowels. We chose spellings by stem so compounds and Tatar inflections reuse the same reading. The converter defaults to `ts` for unreviewed stems.

| Pattern | Examples |
|---|---|
| `s` at the start of a stem | `цирк → sirk`, `цифрлы → sifrlı`, `центр → sentr`, `цех → sex` |
| `s` after a consonant | `станция → stansiä`, `Франция → Fransiä`, `француз → fransuz`, `редакция → redaksiä`, `коррупция → korrupsiä`, `коммерция → kommersiä` |
| `ts` between vowels in the stem | `позиция → pozitsiä`, `революция → revolyutsiä`, `муниципаль → munitsipalʼ` |
| Each `ц` evaluated in its own position | `концепция → konsepsiä`, `концентрация → konsentratsiä`, `цивилизация → sivilizatsiä`, `рецепциясе → retsepsiäse` |
| A reviewed stem-final `s` kept before Tatar endings | `немецләрне → nemeslärne`, `абзацын → abzasın`, `комсомолецлар → komsomoleslar`, `полководецы → polkovodesı` |

**Borrowed personal and place names.** We use `ts` for `ц` by default and keep it through Tatar endings. This deliberately departs from §37 so names stay recognizable and `ц` stays distinct from `с`. Examples include `Цветаев → Tsvetayev`, `Церетелиләргә → Tseretelilärgä`, `Цивильск → Tsivilʼsk`, and `Царицынга → Tsaritsınğa`.

Inside a name, `ts` also follows a consonant, as in `Машковцев → Maşkovtsev`, `Варенцов → Varentsov`, `Нагайцова → Nagaytsova`, and `Герцеговинада → Gertsegovinada`. The same stem appears in `Казанцев → Kazantsev` and `Казанцева → Kazantseva`.

**`tz` written as `тц` in names.** We write one `ts` where Cyrillic `тц` represents the single /ts/ sound of `tz`. German examples are `Кратц → Krats`, `Гольвитцер → Golʼvitser`, `ПОППЕЛЬВИТЦ → POPPELʼVİTS`, and `ПУТЦИГЕР-НЕРУНГ → PUTSİGER-NERUNG`. [German orthography rules](https://grammis.ids-mannheim.de/rechtschreibung/6173) · [Kratz](https://www.gda.bayern.de/gvl/archive.xhtml?id=Vz++++++384af158-724c-4bfa-9d2d-2d85c8a64762) · [Gollwitzer](https://iiif.deutsche-digitale-bibliothek.de/binary/d197f364-3333-430a-98d3-7aad17b37967.pdf) · [Poppelwitz](https://www.jordanowslaski.pl/miejscowosci-w-gminie/122) · [Putziger Nehrung](https://kpbc.umk.pl/Content/217065/PDF/Gromadzenie_POPC_007_33_HD_011.pdf)

For Plötzensee, we retain the Cyrillic spelling variants `Плётцензее → Plyotsenzeye` and `Плетцензее → Pletsenzeye`. The variant `Плецензее → Plyotsenzeye` shares the reviewed `yo` reading of `Плётцензее`. [Plötzensee Memorial](https://www.gedenkstaette-ploetzensee.de/en/)

We also apply this reading to the French surname Huntziger, written `Хюнтцигер → Xyuntsiger`. [Bibliothèque nationale de France](https://catalogue.bnf.fr/ark:/12148/cb12472389g) · [Pronunciation guide](https://fr.howtopronounce.com/french/charles-huntziger)

Established Tatar name forms keep their reviewed spelling, as in `Франция → Fransiä`. The source variant `Францийәгә → Fransiyägä` keeps the same `s` and preserves the written `й` as `y`. When the source gives two names, we preserve both, as in `Сарытын (Царицын) → Sarıtın (Tsaritsın)`.

**`ка` in names.** Use `ka` when `ка` belongs to the place name, as in `Цыбулевка → Tsıbulyovka`, `Мястковка → Myastkovka`, and `Демидовка → Demidovka`. Write the attached Tatar dative `-ка` as `-qa`, as in `Козинцевка → Kozintsevqa`, `Арцимовичка → Artsimoviçqa`, `Колокольцевка → Kolokolʼtsevqa`, and `Пфальцка → Pfalʼtsqa`. The dative `Киевка → Kievqa` also keeps the compact `ie` of `Киев → Kiev`.

We use the same `Nenets` stem in `Ненец → Nenets`, `Ямал-Ненец → Yamal-Nenets`, and `Долгано-Ненецкий → Dolgano-Nenetskiy`. The draft uses `Nenes milli okrugı` in §80. We chose `ts` to keep the regional names recognizable and consistent.

The same convention covers the Shakhty trial defendants in `Шахтинецлар → Şaxtinetslar` and the historical epithet `Болгароборец → Bolgaroborets`. The shorter source form gives `Болгаробрец → Bolgarobrets`.

Political terms derived from `Троцкий → Trotskiy` keep `ts` so the link to the surname remains recognizable across inflections and compounds. Examples include `троцкизм → trotskizm`, `троцкийчыларның → trotskiyçılarnıñ`, and `троцкийчы-бухаринчы → trotskiyçı-buxarinçı`. We keep the shorter source form in `Троцкичылар → Trotskiçılar`.

Context distinguishes the personal name `Фриц → Frits` from the wartime common noun `фриц → fris`. The stem-final `s` carries through the Tatar ending in `фрицларны → frislarnı`.

**Dialect transcriptions.** We keep `ts` when `ц` records a dialect pronunciation, as in `цеце → tsetse` and `целтәр → tseltär`.

The same positions apply to scientific and medical loanwords. For example, `цефазолин → sefazolin`, `пинцетлар → pinsetlar`, and `марганец → marganes` use `s`. In `ципрофлоксацин → siprofloksatsin`, the second `ц` sits between vowels and takes `ts`.

We keep the `s` of §37’s `цинк → sink` in `оцинкланган → osinklanğan` (“zinc-coated”). The prefix `о-` puts `ц` between vowels in the written form, and the derived word keeps the spelling of the `sink` stem.

**When sources differ.** We follow the draft for `немец → nemes` and `абзац → abzas`. The draft gives `nemeslärne` in §57, and ANTAT records `nemets` and `abzats`. Carrying `s` through Tatar inflections gives each family one stem spelling, including before a vowel. [ANTAT on немец](https://suzlek.antat.ru/text.php?id=292423&sourname=30&kind=1) · [ANTAT on абзац](https://suzlek.antat.ru/text.php?id=294693&sourname=30&kind=1)

The same stem spelling gives `принц → prins`, `принцессалар → prinsessalar`, `ранец → ranes`, and `броненосецында → bronenosesında`. ANTAT also gives `prins` and records `ranets` and `bronenosets`. The ship name `Принц Евгений` and the place names `СЛАНЕЦ` and `Дворец` keep `ts` in their corpus occurrences. [ANTAT on принц](https://suzlek.antat.ru/text.php?id=295204&sourname=30&kind=1) · [ANTAT on ранец](https://suzlek.antat.ru/text.php?id=293681&sourname=30&kind=1) · [ANTAT on броненосец](https://suzlek.antat.ru/text.php?id=289108&sourname=30&kind=1)

We use the same stem-final `s` for the naval terms `авионосецын → avionosesın`, `эсминецларын → esminesların`, and `миноносецлар → minonoseslar`. The first example preserves the corpus spelling `авио-`. ANTAT records `avianosets` for `авианосец`. [ANTAT on aircraft carrier](https://suzlek.antat.ru/text.php?id=290034&sourname=30&kind=1)

**The `сц` cluster.** Under §37, `ц` after a consonant gives `s`, so `сц` gives `ss` in reviewed words such as `сцеплар → sseplar`, `дисциплина → dissiplina`, `мизансценасында → mizanssenasında`, `абсциссасы → abssissası`, and `люминесцентлы → lyuminessentlı`. ANTAT gives a single `s` in `senariy`. We also use that onset in `сценография → senografiä` and carry it through compounds such as `киносценарийлар → kinosenariylar`. The mixed phrase `дисциплинарный ротага → dissiplinarnıy rotağa` uses the reviewed discipline stem. [ANTAT on дисциплина](https://suzlek.antat.ru/text.php?id=291222&sourname=30&kind=1) · [ANTAT on сценарий](https://suzlek.antat.ru/text.php?id=296090&sourname=30&kind=1) · [ANTAT on абсцисса](https://suzlek.antat.ru/text.php?id=288635&sourname=30&kind=1)

At the join in `Таткультресурсцентр → Tatkulʼtresurssentr`, both `resurs` and `sentr` keep their `s`. We also repaired an OCR error in the source from `Немсц-фашист` to `Немец-фашист`, giving the established `Nemes-faşist`.

Derived terms keep `центр → sentr` after a prefix or another stem. Examples are `европоцентризм → yevroposentrizm`, `педоцентристик → pedosentristik`, and `децентрализация → desentralizatsiä`. The second `ц` in `децентрализация` keeps its intervocalic `ts` in `-izatsiä`.

Organization names in Tatar prose also keep `sentr`, as in `Центросоюз → Sentrosoyuz`, `Татнефть-АЗС Центр → Tatneftʼ-AZS Sentr`, and `СИТИ-центр-2 → SİTİ-sentr-2`.

**Source form.** We preserve written endings, joins, hyphens, and typos, as in `ММЧредакциясенең → MMÇredaksiäseneñ`, `про-дукция → pro-duksiä`, `кон-центрация → kon-sentratsiä`, and `коорупциягә → koorupsiägä`. Other reviewed letter choices carry through, including the two `е` readings in `проекция → proeksiä` and `проекциясе → proyeksiäse`.

Reviewed `s` spellings carry through when a source stem is split (`Фран-ция → Fran-siä`), joined (`партконференция → partkonferensiä`), or recognizable in OCR (`циффрлы → siffrlı`).

In `инциативасы → intsiativası` and `инциаторлары → intsiatorları`, we preserve the omission of `и` and keep the `ts` of the standard stems `инициатива` and `инициатор`, where `ц` is between vowels.

The `s` spelling carries across `Швейцария → Şveysariä` and `Швецарияның → Şvesariänıñ`. The latter preserves the source spelling without `й`.

We use the same `gers` stem for the surname and the frequency unit in `Герц → Gers`, `Герцның → Gersnıñ`, `Герцлар → Gerslar`, and `мегагерц → megagers`. This keeps the written forms consistent across references and preserves the link between the physicist and the unit named after him. [PTB’s history of the hertz](https://oar.ptb.de/files/download/681c518053218de84f08e6c8)

§37 leaves `ц` after a vowel and before a consonant open. We chose `плацдарм → plasdarm` and kept that stem in forms such as `плацдармыннан → plasdarmınnan`. Both the early Russian spelling `пласдарм` and the modern Azerbaijani `plasdarm` support this choice. [Vasmer’s etymological dictionary](https://lexicography.online/etymology/п/плацдарм) · [Azerbaijani orthographic dictionary](https://azerbaycandili.az/Vocabularies/Download/6022/Orfoqrafiya_15.03.2021.pdf)

We also use `s` in that position in `полицмейстер → polismeyster`. The stem carries through Tatar endings, as in `полицмейстерына → polismeysterına`.

**Compounds with a shortened part.** Apply §37 to the retained `ц` in the full word, then shorten it. The `ц` in `специальный` and `социалистический` is between vowels, giving `спецвагон → spetsvagon`, `спецклиникага → spetsklinikağa`, and `соцреализм → sotsrealizm`. The first `ц` of `концентрационный` and the `ц` of `канцелярский` follow `н`, giving `концлагерь → konslagerʼ` and `канцтоварлар → kanstovarlar`. Each new compound of this kind requires the dataset maintainer’s approval of its full form and proposed Zamanalif spelling. [Russian Academy of Sciences on shortened compounds](https://vja.ruslang.ru/sites/default/files/articles/2007/4/2007-4_98-128.pdf)

When `ц` gives `ts` and the following `с` gives `s`, we write `tss`. This preserves the spelling of each part in `Спецстрой → Spetsstroy` and `Монолитспецсервис → Monolitspetsservis`.

**Stem-final `ts` in `блиц-`.** We keep the audible `ts` in the borrowed stem `blits-` as an exception to §37’s stem-final `s`. Both corpus examples use it, with their source spelling and hyphens preserved, in `блиц-нтервью → blits-ntervʼyu` and `блиц-сорауларга → blits-sorawlarğa`.

**Contextual `ts`.** We retain `ts` in selected Russian quotations, names, and inflections to preserve their reading in context. Examples include the following.

- Russian inflections in quotations and titles, such as `цифровой`, `цифровых`, `центнеров`, and `инфекций`.
- Titles and phrases such as `Принципы составления…`, `Большая Советская Энциклопедия`, `Строительные конструкции`, `Концепция федеральных государственных стандартов общего образования`, `земская фракция`, `Царь голод`, and `Комсомолец Татарии`.
- Names such as the street name `Центральная`, `Горьковская дирекция тяги`, `ГОСУДАРСТВЕННАЯ ЖИЛИЩНАЯ ИНСПЕКЦИЯ`, and `Красный доброволец`.
- German newspaper titles retain `ts` in `Цейтунг → Tseytung`, `Националь-цейтунг → Natsionalʼ-tseytung`, and the title ending in `корреспонденц → korrespondents`.

**Short glosses in Tatar prose.** A Russian gloss explaining a Tatar word or phrase follows the same positional rules as a loanword. Examples include `бәя (цена) → bäyä (sena)` and `сарыкчылык фермасы (овцеводческая ферма) → sarıqçılıq ferması (ovsevodçeskaya ferma)`. Other reviewed forms include `жрец → jres`, `щипцы → şçipsı`, and `функций → funksiy`.

**Russian endings in mixed Tatar phrases.** We keep the written endings and use initial `s` in `цельной каннан тыш → selʼnoy qannan tış`, `целевом укытуда → selevom uqıtuda`, and `ценностных → sennostnıx`. The `ц` after `н` also gives `s` in `конфиденциального → konfidensialʼnogo`. In `оценками → osenkami`, we carry the `s` of `цен-` through the prefix `о-`.

The stem `абзац → abzas` keeps its `s` before Russian endings in Tatar clauses, as in `абзацом → abzasom` and `абзаце → abzase`.

The legal term `принципал → prinsipal` follows §37’s `s` after `н`. The same spelling carries into `принципалга → prinsipalğa` and the source variant `принципиал → prinsipial`. The ordinary `принцип` family uses `prinsip` and `prinsibı`.

### Cyrillic `ц` in abbreviations

We write both letters of `TS` in uppercase abbreviation stems, including before lowercase Tatar endings. This keeps the identifier recognizable across forms, as in `МФЦга → MFTSğa` and `ЦКлары → TSKları`. The model identifier `Ц20 → Ts20` keeps its reviewed spelling. [Tatar romanization table](https://geonames.nga.mil/geonames/GNSSearch/GNSDocs/romanization/TABLE_OF_CORRESPONDENCES_FOR_TATAR.pdf) · [GOST §5.3.4](https://meganorm.ru/mega_doc/norm/gost-r_gosudarstvennyj-standart/16/gost_r_7_0_34-2014_natsionalnyy_standart_rossiyskoy.html)

Covered abbreviations are `МФЦ → MFTS`, `ТЭЦ → TETS`, `ЦК → TSK`, `ЦКС → TSKS`, `ЦВР → TSVR`, `ВЦИК → VTSİK`, and the abbreviation stems in `ЦНИИгеолнеруд → TSNİİgeolnerud` and `ТатЦИК → TatTSİK`.

We restored `Цодны` to `ЦОДны` (“data centre” with a Tatar accusative ending) using the capitalization in the parallel Tatar specification. The Latin form `TSODnı` keeps the initialism uppercase and the suffix lowercase. [Tatar specification](https://vysokaya-gora.tatarstan.ru/file/pub/pub_ta_2013657.pdf) · [Russian specification](https://pestreci.tatarstan.ru/file/pub/pub_ta_1990913.pdf)

In reviewed initialisms, `ЦС` gives `TSS` because `Ц` contributes uppercase `TS` and `С` contributes its own `S`. This follows the same capitalization convention as `Я → YA`. The reviewed forms are `ВЦСПС → VTSSPS`, `ВЦСПСның → VTSSPSnıñ`, `ЦСУ → TSSU`, `КЦСР → KTSSR`, and `ЦСКА → TSSKA`. [Unicode CLDR’s Russian romanization rules](https://github.com/unicode-org/cldr/blob/main/common/transforms/Russian-Latin-BGN.xml)

We write `центнер → sentner` in Tatar. Where an inventory uses `ц` for that unit, its short form follows the same initial `s`, as in `150 ц → 150 s`. The quantity and spacing are preserved. The inventory context identifies the unit.

The frequency abbreviation follows `герц → gers`. We write `50 Гц → 50 Gs`, preserving the quantity, spacing, and case.

The reviewed road table uses `ц/б` for cement concrete. We write `s/b`, carrying over the initial `s` of `цемент → sement` and preserving the slash.

In price formulas, `ц` stands for `цена` and takes the same `s` as in `ценалары → senaları`. We write `Сбц → Sbs` for base vegetation prices and `РЦ → RS` for the estimated market price per square metre of housing, preserving the case of each label. [Vegetation compensation formula](https://pravo.tatarstan.ru/file/npa/2021-09/835604/npa_835605.pdf) · [Housing price formula](https://almetyevsk.tatarstan.ru/file/almetyevsk/File/%D0%B3%D0%B0%D0%B7%D0%B5%D1%82%D0%B0%20%281%29%286%29.pdf)

### Doubled Cyrillic `ц`

We keep both Cyrillic letters in consecutive `цц` and write one Latin `ts`. The same convention covers common words, names, and retained typos, as in `пицца → pitsa`, `Гоцци → Gotsi`, `Ниццада → Nitsada`, and `инвестицция → investitsiä`.

### Cyrillic `я` and `ю` in abbreviations

We capitalize both letters of `YA` and `YU` in uppercase abbreviation stems. This keeps the abbreviated part recognizable within company names and across inflected forms. The reviewed forms are `КамгэсЗЯБ → KamgesZYAB`, `ЯАЖнең → YAAJneñ`, `ЯАҖнә → YAACnä`, and `ЮМРның → YUMRnıñ`.

### Tatar initialisms

We use the Tatar name and context to choose Zamanalif letters. We keep the initialism recognizable by preserving its case and spelling when a suffix is attached. For example, `КДУ` (Казан дәүләт университеты) becomes `QDU`, with `КДУда → QDUda` and `КДУның → QDUnıñ`. Other examples include `КФҮ → KFÜ`, `КФҮнең → KFÜneñ`, and `ҖЧҖ → CÇC`. In the mixed-case `АШТhТҮИ → AŞThTÜİ`, we keep the lowercase `h` that represents `һәм` (“and”).

### Official Latin acronyms

We use the organization’s official Latin acronym in `ЮНЕСКО → UNESCO` and preserve the same stem when a Tatar suffix is attached, as in `ЮНЕСКОның → UNESCOnıñ`. This keeps the organization recognizable across scripts. [UNESCO’s official acronym](https://whc.unesco.org/document/105734)

### Personal names and surnames

- We choose the spelling using the name’s linguistic origin and context. Examples include `Мәрьям → Märyäm`, `Кави → Qawi`, `Галәветдинов → Ğaläwetdinov`, and `Егоров → Yegorov`.
- For internal `ия`, we use `iya` when the published spelling identifies that name stem. Examples include `Андриян → Andriyan` and `КИЯСОВ → KİYASOV`, with the source case preserved. We use `Руссиянов → Russiyanov` to match the already reviewed `Руссияновның → Russiyanovnıñ`. [National Library of the Chuvash Republic](https://www.nbchr.ru/eng/index.php/chuvash-studies/) · [Kazan Federal University](https://eng.kpfu.ru/leadership/andrey-kiyasov/)
- We keep `iya` in the reviewed Russian name forms `Киприян → Kipriyan`, `Куприян → Kupriyan`, and `Куприянов → Kupriyanov`. The 1957 bibliography confirms the credited Cyrillic name `К. М. Киприян`. [1957 bibliography](https://uzbekbibliography.library.illinois.edu/Content/PDFs/7-9.1957.pdf.ocr_knizhnaialetopis.pdf)
- We keep the reviewed surname stem `Kiyayev` in `Кияевны → Kiyayevnı` and write the Tatar accusative ending as `-nı`. The museum biography confirms the Cyrillic surname `Кияев`. [Museum biography](https://tatfrontu.ru/person/kiyaev-ivan-lukoyanovich-1905-gr-data-smerti-neizvestna-orden-krasnogo-znameni-1944-g)
- We keep `Дияткова → Diyatkova` with internal `iya` and the feminine ending `-ova`, following the reviewed spelling of the surname in the report.
- The surname in `Алияровның → Aliyarovnıñ` keeps internal `iya` as a reviewed exception. Azerbaijani records attest `Əliyarov` with an explicit `y`. The corpus rendering keeps the initial `А` and the Tatar genitive `-nıñ`. [Azerbaijani Ministry of Defence](https://mod.gov.az/az/pre/56644.html)
- We use compact `iä` in both `Бахтияр → Baxtiär` and `Бәхтияр → Bäxtiär`, following §33 while preserving the written initial vowel. Each stem keeps `iä` in related forms such as `Бахтияров → Baxtiärov`, `Бахтиярованы → Baxtiärovanı`, `Бәхтиярга → Bäxtiärğa`, and `Бәхтиярнамә → Bäxtiärnamä`.
- We apply the same compact `iä` to the reviewed `ияр` names `Камияр → Qamiär`, `Хөснияр → Xösniär`, `Ахияр → Axiär`, `Миндияр → Mindiär`, `Мөхияр → Möxiär`, and `Фәнияр → Fäniär`.
- **`Данияр` exception.** We keep the glide and back vowel in `Данияр → Daniyar`, following the published spelling of Данияр Мөштәри. The uppercase form is `ДАНИЯР → DANİYAR`. [Kazan Federal University proceedings](https://kpfu.ru/staff_files/F_778481143/MAT_EDU_.2023.pdf)
- We write `Аллаһияр → Allahiar` with compact `ia`, following the spelling for the Central Asian poet in the Mardzhani Institute paper. The same stem appears in `Аллаһиярның → Allahiarnıñ` and `Аллаһиярда → Allahiarda`. [Mardzhani Institute paper](https://xn--80aimpg.xn--80aagie6cnnb.xn--p1ai/uploads/libraries/original/473e069a0f6837666d7610b1080efe7a7b9e29d6.pdf?1452510975=)
- We use compact `iä` in `Ахиярова → Axiärova` and `Әхиярова → Äxiärova`, preserving the written initial vowel. The `Diärov` stem also uses compact `iä` across `Дияров → Diärov`, `Диярова → Diärova`, and `Диярова-Әхмәтова → Diärova-Äxmätova`.
- Other reviewed personal names with compact `iä` include `Диянов → Diänov`, `Мөхәммәдияров → Möxämmädiärov`, `Махиянова → Maxiänova`, and `Кияметдин → Kiämetdin`.
- In `Мияссәр → Miässär` and the street name `Мияссаров → Miässarov`, we use compact `iä` and preserve the written vowels in `-ссәр` and `-ссаров`. [Municipal document on the street in Урыссу](https://pravo.tatarstan.ru/tat/file/npa/2025-10/1693540/npa_ta_1693544.pdf)
- We use the same compact `iä` in the given name `Гафият → Ğafiät` and in the surnames `Гафиятов → Ğafiätov` and `Гафиятуллин → Ğafiätullin`. Feminine and inflected forms keep the same stem, as in `Гафиятуллина → Ğafiätullina` and `Гафиятуллинга → Ğafiätullinğa`. The dative `Гафиятовка → Ğafiätovqa` keeps `-ov` and adds the reviewed Tatar suffix `-qa`.
- We use compact `iä` throughout the `Гатият` name group, including `Гатият → Ğatiät`, `Гатиятов → Ğatiätov`, `Гатиятулла → Ğatiätulla`, and `Гатиятуллина → Ğatiätullina`. Initials keep their original punctuation, as in `Х.Х.Гатиятов → X.X.Ğatiätov`.
- We also use compact `iä` throughout the `Гыйният` name group, as in `Гыйният → Ğıyniät`, `Гыйниятова → Ğıyniätova`, `Гыйниятовның → Ğıyniätovnıñ`, and `Гыйниятуллин → Ğıyniätullin`.
- We use compact `iä` in the reviewed name stems `Һидият`, `Идият`, `Әдият`, `Гиният`, and `Хасиятулла`, keeping their written initials and endings. Examples include `Һидиятуллин → Hidiätullin`, `Идиятуллина → İdiätullina`, `Әдиятуллина → Ädiätullina`, `Гиниятуллинга → Giniätullinğa`, and `Хасиятулла → Xasiätulla`. The common-word form also uses compact `iä` in `тәүфыйк-һидият → täüfıyq-hidiät`. [TATARICA on the surname Һидиятуллин](https://tatarica.org/tat/razdely/kultura/literatura/shheslr/galiev-shkt)
- Compound and affectionate names keep compact `iä` at the end of the first name stem, as in `Галиябану → Ğaliäbanu`, `Галиякберов → Ğaliäqberov`, `Нуриякәй → Nuriäkäy`, `Нуриякәем → Nuriäkäyem`, and `Суфиябикә → Sufiäbikä`. The play title `Галиябану` uses the same rendering as the personal name.
- We use compact `ia` in `Ишнияз → İşniaz` to reflect the back `a` identified during pronunciation review. The related forms keep the same stem and their reviewed endings, as in `Ишниязовка → İşniazovqa` and `Ишниязовның → İşniazovnıñ`.
- We use the same compact `ia` in the reviewed name forms `Нияз → Niaz`, `Ниязов → Niazov`, and `Ниязый → Niazıy`.
- We write `Рияз → Riaz` and `РИЯЗ → RİAZ`. Pronunciation review identified the same back `a` as in `Нияз → Niaz`, so we use compact `ia`.
- We use compact `ia` in `Миргазиян → Mirğazian` and `Мирхазиян → Mirxazian`. The Tatar names dictionary relates these names to compounds with Persian `jān` and lists `Яздан` as a variant of `Ширияздан`, for which we use `Şiriazdan` and `Şiriazdanovlar`. In `Ширниязның → Şirniaznıñ`, we use the same `niaz` stem as in `Ишнияз → İşniaz`. [Tatar names dictionary](https://www.tatar.kz/tatar_imena.pdf)
- We retain `Niyaz-` in the historical forms `Ниязкол → Niyazqol`, `Ниязколый → Niyazqolıy`, and `Ниязкулидан → Niyazqulidan`. The biographical study of Kursavi’s Turkmen teacher uses `Niyazkuli` with the written glide. [Biographical study](https://dergipark.org.tr/en/pub/ayt/article/1195243)
- The two corpus spellings `Валияров → Valiarov` and `Вәлияров → Wäliarov` use compact `ia` to preserve the back `a` in both annotations. Each spelling keeps its reviewed initial consonant and the written distinction between `а` and `ә`.
- In the passage thanking Әдип Бари улы Мадияров, we write `Мадияровка → Madiarovqa`. Compact `ia` keeps the back `a` from the reviewed spelling, and `-qa` represents the Tatar dative ending.
- We write `ХӘСИЯНОВ → XÄSİÄNOV` with compact `iä` in the Tatar surname and preserve the uppercase of the source. [Kazan Federal University profile](https://kpfu.ru/pec_print?p_id=10079&p_lang=2)
- We write `ие` as `ie` in surnames, as in `Нуриев → Nuriev` and `Кавиев → Qawiev`.
- We follow §66 of the draft for `Вәлиев → Wäliev` and `Вәлиева → Wälieva`. The same stem appears in `Вәлиевнең → Wälievneñ` and `Сөләйманова-Вәлиева → Söläymanova-Wälieva`. We also carry the `w` of the given names `Габделвәли` and `Шәвәли` into `Габделвәлиев → Ğabdelwäliev` and `Шәвәлиев → Şäwäliev`.
- We use `Qorbanğaliev` throughout the `Корбангалиев` surname family. The initial `к` before back-vowel `о` gives `q`, including in `Корбангалиева → Qorbanğalieva` and `Корбангалиевне → Qorbanğalievne`.
- We use the same `Ğıymadiev` stem in `Гыймадиев`, `Гыймадиева → Ğıymadieva`, and `Гыймадиевна → Ğıymadievna`. The printed split `Гый-мадиева → Ğıy-madieva` keeps its hyphen.
- The surnames `Мингалиев → Minğaliev` and `Миңнегалиев → Miñneğaliev` keep the `ğ` of the given names `Мингали → Minğali` and `Миңнегали → Miñneğali`.
- The surname `Гыйльмиев → Ğıylmiev` uses the same stem as `Гыйльмиева → Ğıylmieva` and `Гыйльмиевнең → Ğıylmievneñ`. In this family the written `ь` is omitted from the Latin spelling.
- The surname variants `Дәүләтгильдиевләр → Däwlätğildievlär` and `Дәүлэтгильдиевләр → Däwletğildievlär` preserve the source's `ә` and `е`, use `ğ`, and omit the soft sign in the Latin spelling.
- We carry the reviewed surname stem into feminine, inflected, and compound forms where we have established the relationship. For example, `Галиев → Ğaliev`, `Галиева → Ğalieva`, `Галиевләр → Ğalievlär`, and `Идрисов-Галиев → İdrisov-Ğaliev` retain the same `Ğaliev` stem, including `v` before the Tatar ending.

### Place names

We write `-ск → -sk` and `-ски → -ski` in city names, preserving the source spelling. The draft’s §62 adds `i` to city names ending in `-ск`. Our convention keeps both written forms and their suffixes, as in `Томск → Tomsk`, `Томскида → Tomskida`, and `Новосибирск, Новосибирскига → Novosibirsk, Novosibirskiğa`.

We keep `Kama` across reviewed forms of the river name and the city name `Түбән Кама`, as in `Камага → Kamağa`, `Каманың → Kamanıñ`, and `Түбән Камадагы → Tübän Kamadağı`.

In `Зөя-Свияжски → Zöyä-Sviyajski`, we preserve both names for the place and the printed hyphen. The second part uses the same `iya` as the reviewed standalone form `Свияжски → Sviyajski`. [Published source](https://tuganzhir.org/wp-content/uploads/2022/03/tuganzhir-N-1-2022.pdf)

We write `Кәүҗияк → Käwciäk` with compact `iä` and final `k` for the village in Sarman District. TATARICA uses the front-vowel ending `-нең` for the river of the same name. [TATARICA entry](https://tatarica.org/tat/razdely/priroda/gidrograficheskaya-set/reki/kiyak)

The written variant `Кәүжияк → Käwjiäk` keeps `j` for `ж` and the same final `k`. We also use compact `iä` in `Миякә → Miäkä`, `Кыргыз-Миякәдә → Qırğız-Miäkädä`, `Иябаш → İäbaş`, and `Биябашы → Biäbaşı`. [ANTAT on Кыргыз-Миякә](https://toponym.antat.ru/toponym/9406) · [ANTAT on Яңа Иябаш](https://toponym.antat.ru/toponym/1475)

We retain `Кемиярви → Kemiyarvi` with `iya` as the reviewed rendering of the Cyrillic place name in the corpus. The city's Finnish spelling is `Kemijärvi`. [City of Kemijärvi](https://kemijarvi.fi/en/city-and-administration/information-about-kemijarvi/)

### Brand and event casing

- `ЕлАЗ → ElAZ` uses the factory’s attested Latin letters and follows the mixed case of the Cyrillic source. [Factory’s English catalogue](https://www.elaz.ru/doc/ELAZ_BL_EN.pdf)
- `Бикафест → Bikafest` follows the festival name’s casing as printed in the source.

### Units and scientific notation

We carry over the source casing and separators in reviewed unit spellings, as in `кВт → kVt`, `кВт·с → kVt·s`, and `мкТл → mkTl`. This keeps the transliteration close to the printed source. Two Cyrillic `рН` occurrences were repaired to their visually identical Latin `pH` in the source and copied verbatim into the target.

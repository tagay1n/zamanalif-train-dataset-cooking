---
language:
  - tt
tags:
  - transliteration
---

# Tatar Cyrillic to Zamanalif

This dataset pairs Tatar sentences in Cyrillic with their Zamanalif Latin transliterations for training and evaluating script conversion. The source documents were converted from PDF and EPUB to Markdown. Selection favors spellings that require context, so their frequency here can differ from their frequency in ordinary Tatar text. [Source dataset](https://huggingface.co/datasets/yasalma/tt-structured-content)

Each JSONL record has an `id`, a `cyrillic` source sentence, and its plain-text `zamanalif` target. Training export selects resolved Tatar sentences, checks alignment, spelling, capitalization, punctuation, whitespace, and digits, and removes exact duplicate pairs.

## Reference and scope

The main reference is the July 2000 orthography draft included with Tatarstan’s 1999 law on restoring the Latin-based Tatar alphabet (No. 2352). Section numbers below refer to that draft. The dataset uses its alphabet and core rules. The conventions below cover places where we preserve a source distinction, follow an established spelling, or resolve a case the draft leaves open. [Reference PDF](docs/Latin%20grafikas%C4%B1%20nigezend%C3%A4%20tatar%20alfavit%C4%B1n%20tor%C4%9F%C4%B1zu%20tur%C4%B1nda.pdf)

Russian, Arabic, and Persian loans make a letter-by-letter mapping insufficient. We use Tatar readings, the written form, and context to choose stems. A clear Russian quotation can follow conventions different from those for the same loan in Tatar prose.

**Find a rule:** [Written form and suffixes](#written-form-and-suffixes) · [е, ё, ия, and я](#е-ё-ия-and-я) · [Apostrophes and hamza](#apostrophes-and-hamza) · [ц and adjacent consonants](#ц-and-adjacent-consonants) · [Names and places](#names-and-places) · [Abbreviations, units, and symbols](#abbreviations-units-and-symbols)

## Written form and suffixes

The target generally keeps source punctuation, whitespace, digits, and capitalization, including unusual joins such as `иде.Сөекле → ide.Söyekle`. Ordinary typos such as `коорупциягә → koorupsiägä` preserve realistic input noise. We repair clear artifacts that would teach an incorrect mapping.

| Feature | Convention and examples |
|---|---|
| Separators and doubling | Keep `2нче → 2nçe`, `2-нче → 2-nçe`, and `2 нче → 2 nçe` distinct. Preserve doubled consonants across suffix boundaries so both the stem and the ending remain visible, as in `съездда → syezdda` and `поездда → poyezdda`. This differs from the reduction in §65. Preserve lexical doubling in `металл → metall` and `металллы → metalllı`. Doubled `ц` has its own rule. |
| Written vowels and `й` | Use `ы → ı`, `ый → ıy`. Keep the written vowel and the presence of `й` in `музыка → muzıka`, `кагыйдә → qağıydä`, `шагыйрь → şağıyr`, `иҗтимагый → ictimağıy`, and `мөстәкыйльлек → möstäqıyllek` (§§33, 39, 75). Keep mixed vowels where written, as in `үзидарә → üzidarä`, `үзидәрә → üzidärä`, `сәламәт → sälamät`, and `гамәлгә → ğamälgä`. |
| Months | Calendar stems follow §40, as in `апрель → aprel`, `июнь → iyün`, `июль → iyül`, `сентябрь → sentäbr`, `октябрь → oktäbr`, and `декабрь → dekäbr`. January uses `гыйнвар → ğiynwar`, combining the draft’s `i` with `y` for the written `й`. Endings and separators carry through in `октябрендә → oktäbrendä` and `ноябрь-декабрь → noyäbr-dekäbr`. Names and Russian date forms keep their stems, as in `Октябрь урамы → Oktyabrʼ uramı` and `ноября → noyabrya`. |
| Tatar suffixes on borrowed stems | Keep the stem and spell the Tatar suffix on its own terms. Write `-qa` for dative `-ка` in `Ринатка → Rinatqa`, `судка → sudqa`, and `банкка → bankqa`, even where §58 prescribes `-ka` for loans ending in `k` or `g`. The `k` in `bank` stays visible. Russian lexical `-ка` keeps `ka`, as in `заявка → zayavka`. The Tatar suffixes `-лау → -law`, `-лык → -lıq`, and `-ныкы → -nıqı` give `дәвалау → däwalaw`, `диспетчерлык → dispetçerlıq`, and `станокларныкыннан → stanoklarnıqınnan`. |

### Consonants, glides, and established stems

- **Sound and origin.** Alongside direct mappings such as `ә → ä`, `җ → c`, and `ң → ñ`, use the consonant appropriate to the word (§§19–20, 30–31). Compare `күл → kül`, `кул → qul`, `вак → waq`, and `вагон → vagon`. Written `къ` gives `q`, as in `тәкъдим → täqdim`. The Tatar color stems carry into `акгвардияче → aqgvardiäçe` and `кызылармеец → qızılarmeyes`. In the Nogai term `мунълау → muñlaw`, `нъ` represents the same nasal as `ң`. [Nogai grammar](https://minlang.iling-ran.ru/grammar/grammaticheskiy-ocherk-nogayskogo-yazyka)
- **Glides and written variants.** Distinguish `товар → tovar` and `тауар → tawar`. Keep `ү` and `в` visible in `әүвәл → äüwäl`, `мөрәүвәт → möräüwät`, and `мөнәүвәр → mönäüwär`. Write `әүс → äws`, as in `кәүсәдә → käwsädä` and `Фирдәүс → Firdäws`, while `Фирдәвес → Firdäwes` and `Фирдавус → Firdawus` reflect their written variants. Established readings give `Зәук → Zäwq`, `саксаул → saqsaul`, and historical `сауты → sawtı`. [Burbiel’s Tatar grammar](https://ibtrussia.org/sites/default/files/files/TTR_Gram_R_web.pdf) · [Study of Ğali Çoqrıy’s works](https://kpfu.ru/staff_files/F1414746606/Gali.Chokryj.mirasy.pdf) · [Comparative Turkic Lexicon, p. 68](https://altaica.ru/LIBRARY/turks/SIGTYA_Leksika.pdf#page=68)
- **Stems across inflections.** Keep established readings in `кәгазьләрдә → qäğäzlärdä`, `фигыле → fiğele`, `шигырьләр → şiğerlär`, and `мәшгульлек → mäşğüllek`. Identifiable variants can share the same stem, as in `Қәгазь → Qäğäz`. Context can also distinguish stems. Burial mounds give `курганнар → qurğannar`. The agricultural term for a silage mound and the Russian city use the stem `kurgan-`. [Tatarstan Academy study, pp. 41–43](https://ft.antat.ru/uploads/185485693b167a3fec-%D0%A1%D0%B0%D1%84%D0%B0%D1%80%D0%BE%D0%B2_2.pdf#page=42) · [Agricultural handbook, p. 97](https://knc.ru/tatniva/wp-content/uploads/sites/5/2024/10/500-%D0%B0%D0%B3%D1%80%D0%BE%D1%81%D0%BE%D0%B2%D0%B5%D1%82%D0%BE%D0%B2-%D0%B8%D1%82%D0%BE%D0%B3.pdf#page=97)

## е, ё, ия, and я

### е and ё

| Context | Convention and examples |
|---|---|
| Ordinary `е` and Russian `ё` | Choose `e`, `ye`, or `yı` according to the word, as in `белем → belem`, `егет → yeget`, and `ел → yıl`. Write `yo` for a known Russian `ё` reading, including when printed as `е`: `шофёр → şofyor`, `зачет → zaçyot`, `актер → aktyor`, `заем → zayom`, and technical `приемник → priyomnik`. In `тяжелые → tyajyolıye`, `yo` records the `ё` reading after `ж`. |
| `ие` and quoted `ние` | Use compact `ie` (§33), as in `тиеш → tieş`, `заданиегә → zadaniegä`, and `Вәлиевнең → Wälievneñ`. Keep a written `й` in `бийер → biyer`. Clear Russian quotations and titles may use `niye` for the glide, as in `проявление → proyavleniye` and `описанием → opisaniyem`. |
| `е` after a vowel | Use plain `e` where the stem has no glide, as in `проект → proekt`, `проекция → proeksiä`, and `траекториясен → traektoriäsen`. A separate glide stays visible in `проектируемых → proektiruyemıx` and `поезд → poyezd`. [Russian Language Institute, §3](https://oross.ruslang.ru/paragraph/3) |

### ия at stem endings and within stems

| Context | Convention and examples |
|---|---|
| End of a stem in Tatar usage | Use `iä` (§33), including in loans, country names, and before Tatar suffixes. Examples are `Россия → Rossiä`, `академиясе → akademiäse`, `орфография → orfografiä`, and `әүлияләрнең → äwliälärneñ`. A written `й` stays visible in `әүлийә → äwliyä`. |
| Clear Russian usage | Use `iya` in Russian phrases, titles, glosses, and identifiable Russian endings, as in `сельского поселения → selʼskogo poseleniya`, `бүлмәләр (помещения) → bülmälär (pomeşçeniya)`, and `преданиям → predaniyam`. Use the Tatar default in ambiguous or mixed context, as in `Поселения буенча → Poseleniä buyınça`. |
| Within a stem | Keep the established reading through inflection. Sections 33 and 39 give both compact `ияк → iäk` and `әдәбият → ädäbiyat`. Other compact stems include `нәшрият → näşriät`, `мәдәният → mädäniät`, and `предприятие → predpriätie`. Compact `ia` keeps back `a` in `мияу-мияу → miaw-miaw`, `бадиян → badian`, and `Һәфтияк → Häftiak`. |
| Audible glide within a stem | Use `iya` with the Russian glide and back vowel in `макияж → makiyaj`, `Свияжски → Sviyajski`, and `приямкалар → priyamkalar`. The Arabic quotation `биядик → biyadik` also has a consonantal `y`. [Russian Language Institute, §3](https://oross.ruslang.ru/paragraph/3) |

In Russian sequences with `я → ya` and `й → y`, keep both cues even when the result repeats `y`, as in `Крайняя → Kraynyaya` and `гуляй → gulyay`.

Choose `ya` or `yä` for the stem and keep it through suffixes. The suffix follows its own written vowel. Thus `идея → ideya` gives `идеяләр → ideyalär`, and `өяз → öyäz` gives `өязендәге → öyäzendäge`. The draft gives `хыянәт → xıyänät` (§32), which carries into `хыянәтчеләрнең → xıyänätçelärneñ`. The same principle gives `ямь → yäm` and `ямьсез → yämsez`, or `ящик → yaşçik` and `ящиклар → yaşçiklar`.

The stem vowel also stays when the written `ь` drops before a vowel, as in `җинаять → cinayät` and `җинаятенә → cinayätenä`. The spelling variants `вазгыять → wazğıyät` and `вәзгыять → wäzğıyät` share `yä` and preserve their written first vowels.

A Russian loan stem can keep `ya` before a front-vowel Tatar suffix, as in `статья → statya` and `статьяләренә → statyalärenä`, or `крестьян → krestyan` and `крестьяненең → krestyaneneñ`.

### я in Arabic and Persian loans

Use `ä` where the Tatar reading has a front vowel without a glide. The draft gives general sound-based guidance (§§2, 20, 33, 39). Actual readings vary by family, as in `инкяр → inqär` and `сәяхәт → säyäxät`. Both `kä` and `qä` are possible, depending on the consonant. Keep the rest of the stem and its endings visible.

| Pattern | Corpus examples |
|---|---|
| `кя → qä` | `кяфер → qäfer`, `кяферлек → qäferlek`, `әфкярыны → äfqärını`, `кярханәләрен → qärxanälären`, `маликянә → maliqänä`, `имкян → imqän`, `никях → niqäx`, `Закятның → Zaqätnıñ`, `зәкятне → zäqätne`, `кямил → qämil`, `кяһин → qähin`, `кяшки → qäşki`. The variant `кәфер → käfer` has its own stem. |
| `кя → kä` | `кяне → käne`, `мәкян → mäkän`, `кятиб → kätib`, `сәркятиб → särkätib`, `Микяил → Mikäil`, `шөрәкясе → şöräkäse`. The reviewed `-кяр`, `-кәр`, and `-карь` variants share `-kär` in `сәнгатькяр → sänğatkär`, `фидакарь → fidakär`, `ядкяр → yädkär`, and `пәрһизкяр → pärhizkär`. |
| `ля → lä` | `Тәгаля → Täğalä`, `ислях → isläx`, `хиляф → xiläf`, `Киляб → Kiläb`, `истикъляль → istiqläl`, `Һилял → Hiläl`, `иэтиляф → iʼtiläf`, `лязим → läzim`, `ляземлеге → läzemlege`, `имля → imlä`, `Әбел-Галя → Äbel-Ğalä`, `голяма → ğoläma`, `Игълям → İğläm`, `хәляс → xäläs`. In `мөляеманә → möläyemanä`, the `y` belongs to the following `е`. |
| `лля → llä` | `вәссәллям → wässälläm`, `фәлляхы → fälläxı`, `Миллят → Millät`, `Хәлляж → Xälläj`, and `әл-Хәлляҗгә → äl-Xälläcgä`. The last two preserve the distinction between `ж` and `җ`. |
| Other front-vowel readings | `мөкяләмә → möqälämä`, `сягать → säğat`, `иминят → iminät`, `сәляхиятләре → säläxiätläre`, `рәүҗият → räwciät`, `хөкүмәтгяһларың → xökümätğählarıñ`, and `Нязиф → Näzif`. |

Written vowel variants can remain distinct, as in `бәлягате → bäläğate` and `бәлагать → bälağat`, or `калямне → kalämne` and `кәляме → käläme`. In historical book titles, `салят → salät` gives `әс-салят → äs-salät`. The Arabic word *ṣalāt* has no glide, and the attested Tatar spelling `әс-саләт` supports the front vowel. [Tatar Academy etymological dictionary](https://suzlek.antat.ru/about/Etim2015.pdf) · [Quranic Arabic Corpus](https://corpus.quran.com/qurandictionary.jsp?root=Slw) · [Tatarstan Academy of Sciences, p. 23](https://www.antat.ru/ru/iyli/publishing/book/2024/%D0%A0%D1%83%D1%85%D0%B8-%D0%BC%D0%B8%D1%80%D0%B0%D1%81%2025-%20%D0%9C%D3%99%D0%B4%D1%80%D3%99%D1%81%D3%99%D0%BB%D3%99%D1%80.pdf#page=23)

## Apostrophes and hamza

§35 uses the apostrophe for hamza and for soft consonants after back vowels in Russian loans. The dataset uses the modifier-letter apostrophe `ʼ` for these readings, as in `Польша → Polʼşa`, `Ольга → Olʼga`, and `Севастопольдә → Sevastopolʼdä`. Other loan spellings can also preserve it, as in `автомобиль → avtomobilʼ`. In Russian transcriptions of Mandarin, it keeps syllable-final `нь` distinct from `н`, as in `Чэнь → Çenʼ` and `Шаньдун → Şanʼdun`. [Palladius correspondence table](https://aclanthology.org/www.mt-archive.info/10/AMTA-2012-Young.pdf#page=1)

A separating `ь` before a vowel can be represented by the glide alone. Write Russian separating `ьи → yi` in names and ordinary words, as in `Марьино → Maryino` and `семьи → semyi`. The draft also uses the glide alone in `компьютер → kompyuter` and `пьеса → pyesa` (§§85, 93). The dataset follows the same pattern in `интервью → intervyu`, `тьютор → tyutor`, `ателье → atelye`, `премьер → premyer`, and `семья → semya`. Other examples include `Илья → İlya`, `Ильинка → İlyinka`, `Соловьёв → Solovyov`, and `Нью-Йорк → Nyu-York`. Write `жье → jye` and `жья → jya`, as in `Поволжье → Povoljye` and `Поволжья → Povoljya`, because `ж` stays hard. Treat each sign separately in `Козьмодемьянск → Kozʼmodemyansk`. Preserve a printed apostrophe when it belongs to the name or marks a boundary, as in `д'Артаньян → d'Artanyan` and `EMSD'та → EMSD'ta`. In `об'ектларын → obyektların`, the printed apostrophe serves as a hard sign and the target records the glide. [Russian Language Institute, §3](https://oross.ruslang.ru/paragraph/3)

Keep both `ʼ` and `y` when the reviewed reading preserves consonant softness as well as a glide. §35 shows both in `talʼyan` and `konʼyak` after back vowels. In some front-vowel loans, the same distinction preserves the audible soft `l`, as in `рельеф → relʼyef`, `модельер → modelʼyer`, `бильярд → bilʼyard`, `трельяжи → trelʼyaji`, and `эскадрильялары → eskadrilʼyaları`.

The reviewed `льо` and `ньо` spellings use `lʼyo` and `nʼyo` to record both consonant softness and the glide before `o`. Examples include `батальон → batalʼyon`, `павильон → pavilʼyon`, `почтальон → poçtalʼyon`, `гильотинада → gilʼyotinada`, and `компаньоны → kompanʼyonı`. [Russian Language Institute, §3.5](https://oross.ruslang.ru/paragraph/3)

The glide alone is sufficient for reviewed `рье` families such as `барьер → baryer`, `карьера → karyera`, `курьер → kuryer`, and `интерьерын → interyerın`. The same treatment applies to reviewed `нье` forms such as `варенье → varenye`, `жалованье → jalovanye`, and `шифоньер → şifonyer`, and to `дья` forms such as `судья → sudya` and `дьяконнар → dyakonnar`. These back-vowel examples depart from §35's convention for marking consonant softness. The dataset uses the glide alone in `стье` and `стья` forms such as `счастье → sçastye` and `листья → listya`, and in `статья → statya`, where the law in the reference PDF writes `statʼya`.

### Reviewed hamza spellings

Hamza is a glottal stop that can be difficult to hear in everyday speech. Cyrillic can represent it with `э`, `ь`, or `ъ`, which also serve other purposes. We use `ʼ` for reviewed stems supported by the draft (§35), historical attestations, or the original Arabic. Once established, the mark carries through inflections.

| Family | Forms |
|---|---|
| Common stems | `җөрьәт → cörʼät`, `иэтиляф → iʼtiläf`, `маэмай → maʼmay`, `мәсьәлә → mäsʼälä`, `мәсьүл → mäsʼül`, `мөэмин → möʼmin`, `тәэкид → täʼkid`, `тәэсир → täʼsir`, `тәэсис → täʼsis` |
| Variants of `тәэмин` | `тәэмин → täʼmin`, `гәэмин → gäʼmin`, `теэмин → teʼmin`, `тээмин → teʼmin`, `төэмин → töʼmin`, `тәэ-мин → täʼ-min`, `тәэ → täʼ` before a page break |
| Variants of `мәсьәлә` | `мәсьә-ләдә → mäsʼä-lädä`, `мәсьәлсенә → mäsʼälsenä`, `масьолалере → masʼolalere`, `мосьоләләрен → mosʼolälären`, `мосьэлэлэрен → mosʼeleleren` |
| Variants of `мөәллиф` | `мөәллиф → möʼällif`, `мөәллифләре → möʼällifläre`, `мөәллифләренең → möʼällifläreneñ`, `мөэллифнең → möʼellifneñ` |
| Historical vocabulary and titles | `мәэзүн → mäʼzün`, `маэзун → maʼzun`, `мәэмүрләрендән → mäʼmürlärendän`, `мээмүриятләрендә → meʼmüriätlärendä`, `мөәссир → möʼässir`, `тәэссорат → täʼssorat`, `маэөз → maʼöz`, `фәридатилгыйшәэи → färidatilğıyşäʼi`, `Миръател-әхлак → Mirʼatel-äxlaq` |
| Names and Quran spellings | `Мәэмүн → Mäʼmün`, `Луэйи → Luʼeyi`, `Әбу Люьлюьә → Äbu Lyuʼlyuʼä`, `Яэҗүҗ → Yäʼcüc`, `Мәэҗүҗ → Mäʼcüc`, `Коръән → Qorʼän`, `Куръән → Qurʼän`, `Көрьән → Qörʼän` |
| Arabic quotations | `әсʻәлүкә → äsʼälükä`, `җәләʻә → cäläʼä`, `зәәъикат → zääʼiqat`, `ләһүәлбәләъүл → lähüälbäläʼül`. [Quran 3:185](https://quran.com/ali-imran/185) · [Quran 37:106](https://quran.com/as-saffat/106) |

Context distinguishes `Көрән → Qörʼän` for the Quran from `көрән → körän` for the color brown. The shorter spellings `Яҗүҗ → Yäcüc` and `Мәҗүҗ → Mäcüc` follow the written forms. In `кальга → qalğa`, we leave the softness of `l` implicit to avoid implying hamza at the position of Arabic ʿayn. [Tatar lexicology, p. 186](https://www.antat.ru/ru/iyli/publishing/book/2021/%D0%9B%D0%B5%D0%BA%D1%81%D0%B8%D0%BA%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D1%8F_3_%D1%82%D0%BE%D0%BC-%D0%A7.2%202018%20%281%29.pdf#page=186)

## ц and adjacent consonants

For adapted loans, §37 gives `s` at the beginning or end of a word and after a consonant, and `ts` between vowels. Apply the position within the stem and carry the spelling through Tatar endings. Unreviewed suggestions default to `ts`.

| Case | Convention and examples |
|---|---|
| Position and context | `цирк → sirk`, `станция → stansiä`, `позиция → pozitsiä`, `абзацын → abzasın`. Evaluate both instances in `концентрация → konsentratsiä`. Keep the `s` of `цинк → sink` in `оцинкланган → osinklanğan`. Use `sentner` in Tatar and `tsentnerov` in the Russian phrase `15-18 центнеров с гектара`. Tatar explanatory glosses can use the adapted form, as in `бәя (цена) → bäyä (sena)`. Lexical readings give `плацдарм → plasdarm` and `полицмейстер → polismeyster`, while dialect transcription can retain `целтәр → tseltär`. |
| Shortened compounds | Check the expanded word. The `ц` is intervocalic in `специальный` and follows `н` in `концентрационный`, giving `спецвагон → spetsvagon` and `концлагерь → konslagerʼ`. The borrowed `блиц-` keeps `ts` in `блиц-сорауларга → blits-sorawlarğa`. |
| `цц` and `сц` | Doubled `ц` gives one `ts`, as in `пицца → pitsa`, `Ниццада → Nitsada`, `Гоцци → Gotsi`, and `инвестицция → investitsiä`. In `дисциплина → dissiplina`, `сц` gives `ss`. The established `сценарий → senariy` uses one `s`. |
| `цс` across a boundary | Keep `tss` when `ts` meets a separate `s` in `Спецстрой → Spetsstroy`, `Монолитспецсервис → Monolitspetsservis`, and `Бельцский → Belʼtsskiy`. This preserves the compound or suffix boundary and distinguishes `Бельцский` from `Бельцкий`. [1940 newspaper printing of the law](https://electro.nekrasovka.ru/books/6149471/pages/1) |
| `ц` and `тц` in names | Names usually retain `ts` for recognition, as in `Цветаев → Tsvetayev`, `Казанцев → Kazantsev`, and `Ямал-Ненец → Yamal-Nenets` (§80 gives `Nenes`). Use one `ts` when `тц` represents a single affricate, as in `Хюнтцигер → Xyuntsiger` and `Кратц → Krats`. `Плётцензее`, `Плетцензее`, and `Плецензее` all give `Plyotsenzeye`, with `yo` and one `ts` across the variants. Established readings include `Франция → Fransiä` and the shared `s` in the surname `Герц → Gers` and the unit `герц → gers`. [Plötzensee Memorial](https://www.gedenkstaette-ploetzensee.de/en/) |

## Names and places

### Surnames in Tatar and Russian passages

Many Tatar surnames were adapted to Russian spelling. Those forms can lose `ң`, `җ`, `һ`, `ә`, `ү`, and `ө`, and Cyrillic `г` and `к` alone do not tell us whether the name uses `g` or `ğ`, or `k` or `q`. A Russian-style ending such as `-ев` can occur with either reading. Even when we can identify the person, the Cyrillic and the surrounding text may leave the intended pronunciation uncertain.

Use the Tatar reading when the passage supports it, as in `Галиев → Ğaliev` in Tatar prose. Use the Russian reading in a clearly Russian passage, as in `Галиев → Galiev` in a Russian quotation or a reproduced Russian document. This keeps the name readable alongside the surrounding text, and it can give the same person two spellings. In a bare list or a short mixed-language fragment, keep the established form unless there is clear evidence for another reading. Once a reading is established, carry the stem through added Tatar suffixes, as in `Ğaliev → Ğalievneñ`. An attested pronunciation or a verified parallel name can help resolve difficult cases.

### Other name conventions

| Decision | Examples |
|---|---|
| Recognize established forms | `Кави → Qawi` and `Егоров → Yegorov`. Examples of the Russified form include `Гилязев → Gilyazev` and `Гилязовага → Gilyazovağa`. The Tatar form appears in `Гыйләҗевнең → Ğıyläcevneñ`. |
| Omit the Russian softness mark in Tatar personal names | A non-separating `ь` in a Russian spelling of a Tatar given name, surname, or patronymic does not add a sound in the Tatar reading. Use the same rule in Tatar and Russian passages, as in `Илдар / Ильдар → İldar`, `Гыйльфанович → Ğıylfanoviç`, and `Абульханов → Abulxanov`. Keep the source spelling and apply the separate glide and hamza rules where they are relevant. |
| Use the established reading of stage names | `Ильская → İlskaya` reflects the association with Tatar `ил` that Фатыйма describes in her memoir. The established theatre names `Болгарский → Bolgarskiy` and `Болгарская → Bolgarskaya` keep `g` in Tatar prose. Carry the stage name through Tatar suffixes, as in `Болгарскаяга → Bolgarskayağa` and `Шамильский → Şamilskiy`, `Шамильскийның → Şamilskiynıñ`. [Фатыйма Ильская’s memoir](https://kitaphane.tatarstan.ru/tat/ilskaya/st1.htm) · [Tatar theatre encyclopedia](https://tatarica.org/tat/razdely/kultura/iskusstvo/teatr/personalii/bolgarskaya-glsem) |
| Preserve the wording of a historical title | Хөсәен Фәезханов’s manuscript title `Касимский ханлыгы → Kasimskiy xanlığı` keeps `k` in its Russian adjective. In the Tatar village list pairing `Касим Итяев` with `Касимов авылы`, the shared stem gives `Qasim` and `Qasimov`. [Manuscript description](https://kazanutlary.ru/j-archive/journal-materials/2002-3/tarikh-bitlren-aktarganda) |
| Resolve soft signs in shared personal names from context | §35 explains softness after back vowels in Russian loans, as in `Ольга → Olʼga`. Shared names with front vowels are harder to resolve. The same Cyrillic spelling can have different readings, and a Tatar passage can still leave the reading unclear. Use the established Tatar reading where the context supports it, as in `Marsel` for `Марсель Галиев`. Use `Marselʼ` for `Марсель Кашен` and preserve the reviewed spellings `Василь → Vasilʼ` and `Гильман → Gilʼman`. When the reading remains uncertain, preserve the written distinction, as in `Марсель → Marselʼ` for the beekeeper identified only by his first name and `Рафаэль → Rafaelʼ` for the historian Степанов. |
| Use an attested Latin spelling where it guides recognition | `Голль → Goll`, `Роальд Сәгъдиев → Roald Säğdiev`, `Эйзенхауэр → Eisenhower`, `Кямал → Kemal`, `Альта → Alta`, `Ркаил → Rkail`, and `Хива → Xiva`. For `Азертюрк → Azertürk` and `Алявия → Aläviya`, keep the evidence from the original-language surname alongside the cues in the written source. `Бьярмия → Biarmia` and `Бьярмланд → Bjarmaland` use the historical Latin forms. [University of Maryland](https://www.umdphysics.umd.edu/directory/faculty/emeritus.html?start=5) · [U.S. National Archives](https://www.archives.gov/nhprc/projects/catalog/dwight-eisenhower) · [Xiva city administration](https://gov.uz/oz/xivashahar/pages/about) |
| Keep the established vowel or glide | `Яушевлар → Yawşevlar`, `Рәүф → Räüf`, `Гаптерәүф → Ğapteräüf`, `Гатаулла → Ğataulla`, and `Гатауллин → Ğataullin`. Different written vowels give `Вәдим → Vädim` and `Вадим → Vadim`. Both `Нәккаш` and `Нәкъкаш` give `Näqqaş`, with a doubled `q` through the family. [Burbiel’s Tatar grammar](https://ibtrussia.org/sites/default/files/files/TTR_Gram_R_web.pdf) · [World Calligraphy Museum](https://www.calligraphy-museum.com/en/participants/ru/Nazip_Ismagilov) |
| Preserve the established `ия` reading | `Гафият → Ğafiät`, `Бахтияр → Baxtiär`, and `Бәхтияр → Bäxtiär` use compact `iä`. `Нияз → Niaz` and `Рияз → Riaz` use compact `ia` for back `a`. `Даниял → Daniyäl`, `Данияр → Daniyar`, and `Кемиярви → Kemiyarvi` retain their established glide and vowel. |
| Keep written place-name endings | Use `Томск → Tomsk` and `Томскида → Tomskida` according to the source, preserving final `-ск` where §62 adds a vowel. Use `ka` inside a place name such as `Цыбулевка → Tsıbulyovka` or `Демидовка → Demidovka`. Use dative `qa` when the ending is an attached Tatar suffix, as in `Козинцевка → Kozintsevqa` in reference to a person. |
| Respect variants and context | `Нокса → Noksa` and `Елаур → Yılaur` follow the attested source forms. `Колосау → Kolosaw` and `Колосовка → Kolosovka` preserve the two written names. The Crimean peninsula gives `Крым → Qırım`. The wartime settlement keeps its Russian stem in `СТАРЫЙ КРЫМНЫ → STARIY KRIMNI`. [Tatarstan place-name register for Нокса](https://toponym.antat.ru/toponym/1476) · [Tatarica on Crimea](https://tatarica.org/tat/razdely/istoriya/srednie-veka/gosudarstva/kyrym-hanlygy) |

Ethnonyms can also depend on context. Use `казаклар → qazaqlar` for Kazakhs and `казаклар → kazaklar` for Cossacks. The place name gives `Казаклар → Kazaklar`. Use `калмык → qalmıq` and `калмыклар → qalmıqlar` for the Tatar ethnonym, with `k` in the Russian forms `Калмыкия → Kalmıkiä` and `Калмыков → Kalmıkov`. [Tatar explanatory dictionary](https://speak.tatar/en/dict/tat-tat/qazak/) · [Tatarica on the Don Cossacks](https://tatarica.org/tat/razdely/istoriya/srednie-veka/znachimye-sobytiya/1670-1671-ellardagy-krstiyannr-kuzgalyshy)

## Abbreviations, units, and symbols

Keep the abbreviated stem’s case through suffixes, as in `КДУ → QDU` and `КДУның → QDUnıñ`. Use the expanded language form when it changes the reading. `КАИ → QAİ` stands for Tatar *Qazan aviatsiä institutı*, while `КАИ → KAİ` stands for the Russian name. A documented Latin form can supply the stem, as in `ЮНЕСКОның → UNESCOnıñ` and `ЕлАЗ → ElAZ`. [Tatarstan heritage committee](https://okn.tatarstan.ru/tat/index.htm/news/2380336.htm)

For an initialism formed from a Tatar phrase, take the first Latin letter of each expanded word. This gives one `Y` for a word beginning with `Е`, `Я`, or `Ю` when its Latin form starts with `y`. The expanded words also determine choices such as `k/q` and `g/ğ`. An initialism carried over in its Russian form uses Russian-loan letter mappings, including `Я → YA`, `Ю → YU`, and `Е → YE` where the Russian reading has the glide. Administrative identifiers follow the established forms below. For example, `КамгэсЗЯБ → KamgesZYAB` uses `YA` for the `Я` in *завод ячеистых бетонов*. [Naberezhnye Chelny business reporting](https://chelny-biz.ru/news/635324/)

| Tatar initialism | Expanded phrase | Latin form |
|---|---|---|
| `ГТХКһәмЯКТИК` | emergency and fire-safety commission abbreviations joined by `һәм` | `ĞTXKhämYQTİK` |
| `КҖП` | күптармаклы җитештерү предприятиесе | `KCP` |
| `КККны` | каты коммуналь калдыклар | `QKQnı` |
| `КУУГ` | коммуникатив универсаль уку гамәлләре | `KUUĞ` |
| `КФҮга` | күпфункцияле үзәк | `KFÜğa` |
| `КХР`, `КХРның` | Кытай Халык Республикасы | `QXR`, `QXRnıñ` |
| `СЮКБОларда` | социаль юнәлешле коммерциячел булмаган оешмалар | `SYKBOlarda` |
| `ТАКШ` | Төньяк Америка Кушма Штатлары, a historical abbreviation for the United States | `TAQŞ` |
| `ТРЯИФ` | Татарстан Республикасы яшьләр иҗтимагый фонды, here «Сәләт» | `TRYİF` |
| `ТЯГ` | Татарстан — яңа гасыр | `TYĞ` |
| `ҮЯВ`, `ҮЯВдә` | үпкәләрне ясалма вентиляцияләү | `ÜYV`, `ÜYVdä` |
| `ФДКУГА` | федераль дәүләт казна учреждениесе, with uppercase dative `-ГА` | `FDKUĞA` |
| `ЭЯСС` | likely эшче яшьләрнең социалистик союзы | `EYSS` |
| `ЮВЛдан` | югары вольтлы линия | `YVLdan` |
| `ЮЙК` | юл йөрү кагыйдәләре | `YYQ` |
| `ЯАҖнә` | ябык акционерлык җәмгыяте | `YACnä` |
| `ЯККШӘ` | яшелчәчелек коммерциягә карамаган ширкәт әгъзасы | `YKQŞÄ` |
| `ЯҮМР` | Яшел Үзән муниципаль районы | `YÜMR` |

Keep the source punctuation and spacing in short forms. `ю.к.к. → y.k.k.` abbreviates *юнәлеш төрләренең күзәтелү күләме*, and `а/ю → a/y` abbreviates *автомобиль юлы*. Personal initials also use compact letters, as in the `Ю → Y` of `В.Ю Төхвәтуллинның`, with the source dots preserved.

| Rule | Examples |
|---|---|
| Initial `Е → E` in administrative identifiers | `ЕГИССО → EGISSO`, `ЕГИСТ → EGIST`, `ЕГРИП → EGRIP`, `ЕГРН → EGRN`, `ЕГРП → EGRP`, `ЕГРЮЛ → EGRUL`, `ЕПГУ → EPGU`, `ЕГИСТа → EGISTa`, `ЕГРИПка → EGRIPqa`. |
| `Ц → TS` in initialisms | `МФЦ → MFTS`, `ТЭЦ → TETS`, `ЦК → TSK`, `ЦКС → TSKS`, `ЦВР → TSVR`, `ВЦИК → VTSİK`, `ЦНИИгеолнеруд → TSNİİgeolnerud`, `ТатЦИК → TatTSİK`, `ЦОДны → TSODnı`, `МФЦга → MFTSğa`, `ЦКлары → TSKları`. The model identifier gives `Ц20 → Ts20`. |
| Adjacent initials | Each initial contributes its letters, giving `ВЦСПС → VTSSPS`, `ВЦСПСның → VTSSPSnıñ`, `ЦСУ → TSSU`, `КЦСР → KTSSR`, `ЦСКА → TSSKA`, and `НТЦ → NTTS`. |
| Units and contextual short forms | The expanded term gives `150 ц → 150 s` for centners, `50 Гц → 50 Gs` for hertz, and `ц/б → s/b` for cement concrete. Price labels use the initial of `цена → sena`, giving `Сбц → Sbs` and `РЦ → RS`. |
| Scientific symbols and Roman numerals | Use conventional Latin symbols such as `37 °С → 37 °C` and `pH`. Source `рН` is repaired to `pH`. In numeral contexts, Cyrillic lookalikes yield Latin numerals, as in `ХХ → XX` and `ХІХ → XIX`. |

### Islamic honorifics

Keep the written spacing, dots, and parentheses. The blessing for Muhammad appears as `с.г.в. → s.ğ.w.`, `с. г. в. → s. ğ. w.`, `сгв → sğw`, `с.г.с. → s.ğ.s.`, and `сагв. → sağw.`. Both `с.г.в.с.` and `с.г.у.с.` give `s.ğ.w.s.`. Tatar endings stay outside parentheses, as in `(с.г.в.)нең → (s.ğ.w.)neñ`. The ligature `ﷺ` is preserved, and `г.с. → ğ.s.` abbreviates `галәйһиссәләм` (“peace be upon him”). [Миллият сүзлеге](https://kazanutlary.ru/images/uploads/ckeditor/pdf/5f1dc303af351_2004_5.pdf#page=173)

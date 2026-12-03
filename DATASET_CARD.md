---
language:
  - tt
tags:
  - transliteration
---

# Tatar Cyrillic to Zamanalif

This dataset pairs Tatar sentences in Cyrillic with their Zamanalif Latin transliterations for training and evaluating script conversion. The source sentences come from Tatar documents converted from PDF and EPUB to Markdown. Selection favors spellings that require context, so their frequency in this dataset can differ from their frequency in ordinary Tatar text. [Source dataset](https://huggingface.co/datasets/yasalma/tt-structured-content)

Each JSONL record has an `id`, the source sentence in `cyrillic`, and its plain-text transliteration in `zamanalif`. The export includes resolved Tatar sentences, checks alignment, spelling, casing, punctuation, whitespace, and digits, and removes exact duplicate pairs.

## Reference and scope

Our main reference is the July 2000 orthography draft in the PDF containing Tatarstan’s 1999 law on restoring the Latin-based Tatar alphabet (No. 2352). Section numbers in this card refer to the draft. The dataset follows its alphabet and core spelling rules. Where the draft leaves a case open or its spelling would obscure the written source or a name, the dataset uses the conventions below. The card may be updated as inconsistencies are corrected. [Reference PDF](<docs/Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>)

Regular mappings include `ә → ä`, `ө → ö`, `ү → ü`, `җ → c`, `ң → ñ`, and `һ → h`. Sound, vowel harmony, and word origin also matter, as in `күл → kül`, `кул → qul`, `вак → waq`, and `вагон → vagon` (§§19–20, 30–31). The many loanwords from Russian, Persian, and Arabic made annotation challenging. Choosing a Zamanalif spelling often required checking the Tatar pronunciation, vowel harmony, and how the word was used in context. Established stems carry through their inflections in `кәгазьләрдә → qäğäzlärdä`, `фигыле → fiğele`, `шигырьләр → şiğerlär`, and `мәшгульлек → mäşğüllek`. The same spelling applies to identifiable variants such as `Қәгазь → Qäğäz`.

## What the dataset preserves

The Nogai literary term `мунълау → muñlaw` (“elegy”) uses `ñ` for the digraph `нъ`, which represents the same velar nasal as Tatar `ң`. The conversion also preserves the written `у` as `u`. [Nogai grammar](https://minlang.iling-ran.ru/grammar/grammaticheskiy-ocherk-nogayskogo-yazyka) · [Source article](https://ft.antat.ru/uploads/501736171291296da8-%D0%A4%D0%A2-2021-2_%283%29_compressed.pdf#page=121)

Targets generally keep the source’s punctuation, whitespace, digits, and case, even in joins such as `иде.Сөекле → ide.Söyekle`. Ordinary typos remain as realistic source noise, as in `коорупциягә → koorupsiägä`. Source edits are reserved for clear artifacts that would teach the wrong mapping. The chemical symbol `pH` uses Latin letters on both sides when printed with Cyrillic lookalikes `рН`. Scientific symbols can also take their conventional Latin form in the target while the source stays as printed, as in `37 °С → 37 °C`.

| Feature | Dataset convention and motivation |
|---|---|
| Separators and doubled letters | Keep source spacing and punctuation in `2нче → 2nçe`, `2-нче → 2-nçe`, and `2 нче → 2 nçe` (§§58, 69). The draft’s §65 reduces some repeated consonants where a suffix joins a loanword, as in `poyezd-dan → poyezdan`. We preserve the written consonants so the end of the stem and the start of the suffix both stay visible, as in `съездда → syezdda` and `поездда → poyezdda`. We also preserve `лл` in `металл → metall` and `металллы → metalllı`. Doubled `ц` follows the separate rule below. |
| Written `ы` and `ый` | Use `ı` and `ıy` to keep source `й` visible, including in `музыка → muzıka` (draft `muzıyka`, §33). Keep `шағыyr`, `ictimağıy`, and `möstäqıyl` across their word families, including `мөстәкыйльлек → möstäqıyllek` (draft `şağir`, `ictimaği`, and `möstäqil`, §§39, 75). |
| Mixed vowel harmony | Keep written `а` and `ә` distinct, as in `үзидарә → üzidarä` and `үзидәрә → üzidärä`. The same principle gives `сәламәт → sälamät` and `гамәлгә → ğamälgä` (draft `sälämät` and `ğämälgä`, §39 and closing note). |
| Soft sign | Use the modifier-letter apostrophe `ʼ` to show consonant softness in Russian loans and names, as in `автомобиль → avtomobilʼ` and `Польша → Polʼşa` (§35). A separating `ь` can also signal a glide. See [Soft signs in names and places](#soft-signs-in-names-and-places). |
| Russian `я` and `й` | Keep `я → ya` and `й → y` in these sequences. `Дальняя → Dalʼnyaya` preserves the soft sign and both instances of `я`. `гуляй → gulyay` preserves the final `й`, and `Крайняя → Kraynyaya` preserves the `й` in `край-` and both instances of `я`. The repeated `y` keeps the source distinctions visible. |
| Month names | Calendar month stems follow the draft’s §40, as in `апрель → aprel`, `июль → iyül`, and `декабрь → dekäbr`. January uses `гыйнвар → ğiynwar`, taking the `i` of the draft’s `ğinwar` and keeping `y` for the written `й`. Written endings carry through, as in `октябрендә → oktäbrendä`, and so do separators, as in `ноябрь-декабрь → noyäbr-dekäbr`. Established names and Russian date forms keep their stems, as in `Октябрь урамы → Oktyabrʼ uramı`, `Декабристлар → Dekabristlar`, and `ноября → noyabrya`. |
| City endings | Preserve `-ск` and `-ски` as written, as in `Томск → Tomsk` and `Томскида → Tomskida` (§62). |

In `әүвәл → äüwäl` and `мөрәүвәт → möräüwät`, we keep the written `ү` and `в` distinct as `ü` and `w`. The spelling carries into `әүвәлгеләрнең → äüwälgelärneñ`, while the source variant `әввәлге → äwwälge` keeps its written double `в`. [Arabic–Tatar–Russian loanword dictionary](https://garap-farsy.narod.ru/moor.htm)

The same principle gives `мөнәүвәр → mönäüwär` (“illuminated”) and carries into the Tatar epithet for Medina, as in `Мәдинәи Мөнәүвәрәнең → Mädinäi Mönäüwäräneñ`. The personal name `Мөнәвәрә → Mönäwärä` reflects its written single `в`. [Tatar etymological dictionary](https://www.antat.ru/ru/iyli/publishing/book/2015/%D0%AD%D1%82%D0%B8%D0%BC%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9%20%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8C-2%20%D1%82%D0%BE%D0%BC.pdf#page=26)

The form borrowed back through Russian keeps `v` in `товар → tovar` and `товарларны → tovarlarnı`. The Tatar variant `тауар → tawar` reflects the glide `w`, as in `тауарларга → tawarlarğa`. Both spellings occur in Tatar, and keeping their distinct stems preserves the variation in the source. [Garipova’s study in *Philology and Culture*, p. 40](https://kpfu.ru/portal/docs/F_257395546/_.1._2025_.Philology.and.Culture.pdf#page=40)

Context determines the stem in `курган`. Burial mounds use the older Turkic stem, as in `курганнар → qurğannar` and `курганнары → qurğannarı`. In the agricultural passage, `курганга` refers to a mound of stored silage. That technical sense likely came through Russian and uses the stem `kurgan-`. The Russian place name `Курган → Kurgan` also keeps `k` and `g`. [Tatarstan Academy study, pp. 41–43](https://ft.antat.ru/uploads/185485693b167a3fec-%D0%A1%D0%B0%D1%84%D0%B0%D1%80%D0%BE%D0%B2_2.pdf#page=42) · [Agricultural handbook, p. 97](https://knc.ru/tatniva/wp-content/uploads/sites/5/2024/10/500-%D0%B2%D0%BE%D0%BF%D1%80%D0%BE%D1%81%D0%BE%D0%B2-%D1%84%D0%B8%D0%BD%D0%B0%D0%BB.pdf#page=97)

In `әүс`, `ү` represents the glide `w`, so we write `äws` in stems and before suffixes. Examples include `кәүсәдә → käwsädä`, `түләүсез → tüläwsez`, `Әүс → Äws`, and `Фирдәүс → Firdäws`. Burbiel records the diphthong `әү → äw`, and the draft uses the same glide in `söyläw` (§§6, 31). The written variants `Фирдәвес → Firdäwes` and `Фирдавус → Firdawus` retain their distinct spellings. [Burbiel’s Tatar grammar, pp. XIX–XX](https://ibtrussia.org/sites/default/files/files/TTR_Gram_R_web.pdf)

The historical title `Зәук әл-ләбиб → Zäwq äl-läbib` uses `wq`, supported by the Arabic-script title `ذوق اللبيب` (*dhawq al-labīb*) and the Tatar spelling `Зәүк әл-ләбиб`. Its stem also appears in `зәүкый → zäwqıy`. The modern form `зәвык → zäwıq` preserves its written `ы`. [Kazan Federal University manuscript catalogue, no. 3780](https://eusp.org/sites/default/files/archive/islamology/Lichnaya_kollektsiya/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%D1%82%D1%8E%D1%80%D0%BA%D1%81%D0%BA%D0%B8%D1%85_%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%B5%D0%B9_%D0%9A%D0%A4%D0%A3.pdf) · [Study of Ğali Çoqrıy’s works](https://kpfu.ru/staff_files/F1414746606/Gali.Chokryj.mirasy.pdf)

For `саксаул → saqsaul` (“saxaul”), two comparative studies record the Tatar form with `q` and `u`. The comparative lexicon uses `w` in the related Bashkir form `saqsawyl`, supporting the choice to retain `u` in the Tatar stem. [Comparative Turkic Lexicon, PDF p. 68](https://altaica.ru/LIBRARY/turks/SIGTYA_Leksika.pdf#page=68) · [Russian Academy of Sciences study, PDF p. 25](https://iling-ran.ru/Normanskaya/normanskaya/06.pdf#page=25)

In a quotation from *Däftäre Çıñğıznamä*, `сауты → sawtı` means “armor.” The historical form uses `ау → aw`, as in the draft’s `тау → taw` (§31). The related modern form `савыты → sawıtı` keeps its written `ы` in the stem. [Published quotation, p. 12](https://ft.antat.ru/uploads/9074163ca468f298cc-%D0%A4%D0%A2-2022-3_%28%D0%B4%D0%BB%D1%8F_%D1%81%D0%B0%D0%B9%D1%82%D0%B0%29_compressed.pdf#page=12) · [Comparative Turkic etymological dictionary](https://altaica.ru/LIBRARY/ESTJA/Estja7.pdf#page=137)

### Hamza

Hamza is a glottal stop that can be hard to hear in everyday speech. Cyrillic can represent it with `э`, `ь`, or `ъ`, which also have other uses. We check the draft (§35), pronunciation, and historical spellings, then carry `ʼ` through inflections. Source variants keep their surrounding letters and separators.

| Words and variants | Dataset spellings |
|---|---|
| Common stems | `җөрьәт → cörʼät`, `иэтиляф → iʼtiläf`, `маэмай → maʼmay`, `мәсьәлә → mäsʼälä`, `мәсьүл → mäsʼül`, `мөэмин → möʼmin`, `тәэкид → täʼkid`, `тәэсир → täʼsir`, `тәэсис → täʼsis` |
| `тәэмин` family | `тәэмин → täʼmin`, `гәэмин → gäʼmin`, `теэмин → teʼmin`, `тээмин → teʼmin`, `төэмин → töʼmin`, `тәэ-мин → täʼ-min`. The fragment `тәэ → täʼ` occurs before a page break that splits `тәэмин`. |
| `мәсьәлә` variants | `мәсьә-ләдә → mäsʼä-lädä`, `мәсьәлсенә → mäsʼälsenä`, `масьолалере → masʼolalere`, `мосьоләләрен → mosʼolälären`, `мосьэлэлэрен → mosʼeleleren` |
| Historical words and names | `мәэзүн → mäʼzün`, `маэзун → maʼzun`, `Мәэмүн → Mäʼmün`, `мәэмүрләрендән → mäʼmürlärendän`, `мээмүриятләрендә → meʼmüriätlärendä`, `мөәссир → möʼässir`, `тәэссорат → täʼssorat`. [Historical Tatar glossary](https://kazanutlary.ru/j-archive/journal-materials/1990-1/ike-yoz-eldan-so-inkyyraz) |
| `мөәллиф` family | `мөәллиф → möʼällif`, `Мөәллиф → Möʼällif`, `мөәллифләре → möʼällifläre`, `мөәллифләренең → möʼällifläreneñ`, `мөэллифнең → möʼellifneñ` |
| Historical titles | `маэөз → maʼöz`, `фәридатилгыйшәэи → färidatilğıyşäʼi`, `Миръател-әхлак → Mirʼatel-äxlaq`. [Turkish Manuscripts Institution](https://kutuphane.osmanlica.com/kitap/2463548) · [Arabic edition catalogue](https://www.nli.org.il/en/books/NNL_ALEPH990039036610205171/NLI) · [Turkish Historical Society catalogue](https://kutuphane.ttk.gov.tr/details?id=594772&materialType=KT&query=Nasihat.) |
| Arabic names | `Луэйи → Luʼeyi`. In `Әбу Люьлюьә → Äbu Lyuʼlyuʼä`, both written `ь` marks become `ʼ` because Arabic `أبو لؤلؤة` has hamza at both positions. The two `yu` sequences follow the written `ю`. [Ibn Hisham’s biography](https://ablibrary.net/book_content/b/2978/95) · [Arabic chronicle](https://ablibrary.net/book_content/b/13629/80) |

Quran spellings preserve the written vowel and retain the name’s `q` and hamza, as in `Коръән → Qorʼän`, `Куръән → Qurʼän`, and `Көрьән → Qörʼän`. Context identifies the signless `Көрән → Qörʼän`. The color word `көрән` is `körän`.

Arabic quotations retain hamza where the original confirms it. Examples include `әсʻәлүкә → äsʼälükä`, `җәләʻә → cäläʼä`, `зәәъикат → zääʼiqat`, and `ләһүәлбәләъүл → lähüälbäläʼül`. [Quran 3:185](https://quran.com/ali-imran/185) · [Quran 37:106](https://quran.com/as-saffat/106)

The paired names `Яэҗүҗ → Yäʼcüc` and `Мәэҗүҗ → Mäʼcüc` preserve hamza where the source writes `э`. The shorter spellings give `Яҗүҗ → Yäcüc` and `Мәҗүҗ → Mäcüc`.

The fortress word `кальга` is written `qalğa`, as in `кальганың → qalğanıñ` and `кальгалар → qalğalar`. The Arabic source `قَلْعَة` has ʿayn (`ع`) after `l`. The Tatar pronunciation has a soft `l`, which we leave implicit so an apostrophe in this position does not suggest hamza. [Саттаров, p. 52](https://archive.nyu.edu/bitstream/2451/43239/1/isawdca_000744.pdf#page=53) · [Татар лексикологиясе, p. 186](https://www.antat.ru/ru/iyli/publishing/book/2021/%D0%9B%D0%B5%D0%BA%D1%81%D0%B8%D0%BA%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D1%8F_3_%D1%82%D0%BE%D0%BC-%D0%A7.2%202018%20%281%29.pdf#page=186)

## е, ё, and vowel sequences

Write Russian `жье → jye` and `жья → jya`, as in `Поволжье → Povoljye`, `Поволжья → Povoljya`, and `Запорожьега → Zaporojyeğa`. The draft leaves these sequences implicit. Section 33 writes the glide as `y`, and §35 uses an apostrophe to mark consonant softness in Russian loans. Here `ж` stays hard, and `y` alone records the glide signaled by the separating `ь`. [Russian Academy orthography reference](https://oross.ruslang.ru/paragraph)

Use `e`, `ye`, or `yı` according to the word, as in `белем → belem`, `егет → yeget`, and `ел → yıl`. A known Russian `ё` reading gives `yo` even when the source prints `е`. Examples include `шофёр → şofyor`, `зачет → zaçyot`, `актер → aktyor`, and `заем → zayom`.

In both technical passages, `приемник` refers to a cartridge receiver, Russian `приёмник`. The Cyrillic source keeps the printed `е`, while the Latin stem records the `ё` reading in `приемник → priyomnik`, `приемникта → priyomnikta`, and `приемникка → priyomnikqa`. [Artillery Museum proceedings, p. 25](https://www.artillery-museum.ru/assets/files/conference-vio-2021-vol-1-web.pdf#page=25)

`Плётцензее`, `Плетцензее`, and `Плецензее` all refer to Berlin’s Plötzensee prison and give `Plyotsenzeye`. The Latin spelling uses `yo` across the three variants and a single `ts` for German `tz`. The Cyrillic source retains each printed spelling. [Plötzensee Memorial](https://www.gedenkstaette-ploetzensee.de/en/)

The same spelling rule applies after `ж`. In `тяжелые → tyajyolıye`, printed `е` stands for the `ё` in `тяжёлые`. The `yo` records that spelling distinction even though Russian has no separate `y` sound here, as in `Биржёвка → Birjyovka`. [Russian Language Institute spelling reference](https://oross.ruslang.ru/abc/part/be?end=14557&start=14257)

- **`ие → ie`** is the §33 default across native words, loans, and names, as in `тиеш → tieş`, `задание → zadanie`, and `Вәлиевнең → Wälievneñ`. A written `й` stays visible in `бийер → biyer`.
- **`ние → niye` in clear Russian quotations and titles** makes the Russian glide explicit. The same book title contains `Назревание → Nazrevaniye` and `проявление → proyavleniye`. Russian inflections keep it too, as in `описанием → opisaniyem` in a cited title. Tatar usage keeps the compact spelling, as in `заданиегә → zadaniegä`.
- **Plain `e` after a vowel** reflects the glide-free reading in the stems of `проект → proekt`, `проекция → proeksiä`, and `траекториясен → traektoriäsen`. It carries through compounds and inflections. In `проектируемых → proektiruyemıx`, the ending has its own `ye`. The `е` in `поезд → poyezd` likewise has a glide. [Russian Language Institute, §3](https://oross.ruslang.ru/paragraph/3)

### How ия changes with the stem and context

**Use `-iä` at the end of a Tatar stem**, including loans and country names. It carries into Tatar endings, as in `Россия → Rossiä`, `академиясе → akademiäse`, and `модернизацияләү → modernizatsiäläw`. The same convention applies across a printed break, as in `энциклопе- дияләргә → ensiklope- diälärgä`.

The Arabic loan `әүлия → äwliä` combines the Tatar diphthong `әү → äw` with the draft’s compact `ия → iä` (§33). The stem carries into forms such as `әүлияләрнең → äwliälärneñ`. When the source writes `й`, we keep it as `y`, as in `әүлийә → äwliyä` and `әүлийалар → äwliyalar`. The Tatar Academy also records dialectal `әүлийә` alongside standard `әүлия`. [Burbiel’s Tatar grammar](https://ibtrussia.org/sites/default/files/files/TTR_Gram_R_web.pdf) · [Tatar Academy dialect study](https://antat.ru/ru/iyli/publishing/book/2021/%D0%9C%D0%9C%D0%9C-%D0%A3%D0%94%D0%9C%D0%A3%D0%A0%D0%A2%D0%98%D0%AF%20-2021.pdf)

**Use `-iya` in clear Russian passages, phrases, titles, and explicit glosses.** With ambiguous or mixed wording, the Tatar default applies. Identifiable Russian case endings such as `-иям`, `-иях`, and `-иями` keep `ya` when embedded in Tatar.

| Context | Example |
|---|---|
| Russian phrase | `сельского поселения → selʼskogo poseleniya` |
| Tatar phrase with an isolated Russian-looking form | `Поселения буенча → Poseleniä buyınça` |
| Russian gloss in Tatar prose | `бүлмәләр (помещения) → bülmälär (pomeşçeniya)` |
| A Russian case ending | `преданиям → predaniyam` |

**Inside a stem, use its established spelling.** The draft gives broad guidance for `ия → iä` in §33, including `ияк → iäk`, yet explicitly writes `әдәбият → ädäbiyat` in §39. The dataset follows those individual spellings and keeps them across the word family, as in `әдәбияты → ädäbiyatı`. Other compact stems include `нәшрият → näşriät` (§77), `мәдәният → mädäniät` (§76), and `предприятие → predpriätie`, which also uses compact `ie`.

- **Back `a` with compact spelling** gives `макияж → makiaj`, `мияу-мияу → miaw-miaw`, `бадиян → badian`, and `Һәфтияк → Häftiak`. The last two retain the back vowel of the Persian forms.
- **An explicit `y` in the stem** can reflect the pronunciation of quoted material or an established loan. In an Arabic prayer, `биядик → biyadik` keeps the consonantal `y` of *biyadika*. The Russian stem in `приямкалар → priyamkalar` keeps `ya` before the Tatar plural. The separate §33 rule for `я` after a consonant gives `Таня → Tanya`.

### я in Arabic and Persian loans

Use `ä` when the Tatar reading has a front vowel without a glide, as in `кяфер → qäfer`, `инкяр → inqär`, `әфкярыны → äfqärını`, `сәркятиб → särkätib`, and `сәляхиятләре → säläxiätläre`. Keep `y` where it is pronounced, as in `сәяхәт → säyäxät`. The draft leaves these loanword readings to its general pronunciation principles (§§2, 20, 33, 39). We decide by word family because loan origin alone cannot establish whether a glide is present. Latin `q` can directly precede `ä`, so forms such as `qäfer` represent both sounds without adding a glide.

| Spelling | Additional corpus examples |
|---|---|
| `ля → lä`, `лля → llä` | `Тәгаля → Täğalä`, `ислях → isläx`, `мөляеманә → möläyemanä`, `хиляфлык → xiläflıq`, `Киляб → Kiläb`, `вәссәллям → wässälläm`, `истикъляль → istiqläl`, `Һилял → Hiläl`, `фәлляхы → fälläxı`, `иэтиляф → iʼtiläf`, `лязим → läzim`, `имля → imlä`, `лязем → läzem` |
| `кя → qä` | `кярханәләрен → qärxanälären`, `маликянә → maliqänä`, `Закятның → Zaqätnıñ`, `имкян → imqän`, `никях → niqäx`, `зәкят → zäqät` |

The same vowel appears in the source spelling `иминят → iminät` and the derived form `иминятләштерүчегә → iminätläşterüçegä`. In `мөляеманә → möläyemanä`, the `y` belongs to the following `е`.

The glide-free stems carry through to `ляземлеге → läzemlege` and `зәкятне → zäqätne`.

The historical book titles `Шөрут әс-салят` and `Тәгълим әс-салят тәрҗемәсе` keep their printed Cyrillic spelling and use `салят → salät` in the Latin text. The Arabic word `صلاة` (*ṣalāt*, “prayer”) has no glide, and the Tatar spelling `Шөрут әс-саләт` supports the front vowel. [Quranic Arabic Corpus](https://corpus.quran.com/qurandictionary.jsp?root=Slw) · [Tatarstan Academy of Sciences, p. 23](https://www.antat.ru/ru/iyli/publishing/book/2024/%D0%A0%D1%83%D1%85%D0%B8-%D0%BC%D0%B8%D1%80%D0%B0%D1%81%2025-%20%D0%9C%D3%99%D0%B4%D1%80%D3%99%D1%81%D3%99%D0%BB%D3%99%D1%80.pdf#page=23)

- **`кяфер` family.** The Arabic loan `кяфер → qäfer` carries the glide-free `ä` into `кяферлек → qäferlek` and `кяферләрнең → qäferlärneñ`. The corpus variant `кәфер → käfer` uses the stem `käfer-`, as in `кәферләр → käferlär`. [Tatar Academy etymological dictionary](https://suzlek.antat.ru/textR.php?id=16514&kind=0&sourname=3)
- **Historical vocabulary.** `кяне → käne` uses `kä` in the phrase `мөрәүвәт кяне` (“source of sincerity”), where Persian `kān` has the figurative sense “source.” `мәкян → mäkän` (“place”) uses the same `кя → kä` reading. In `мөкяләмә → möqälämä` (“conversation”), the dataset uses `qä` for `кя`. The Tatar Academy also attests `мөкәләмә`, which supports the vowel `ä`. [Persian dictionary](https://vajehyab.com/amid/%DA%A9%D8%A7%D9%86) · [Tuqay’s glossary](https://gabdullatukay.ru/news/articles-1911/yana-eserler-quot-hemitnen-heyaty-quot) · [Tatar Academy publication](https://antat.ru/ru/iyli/publishing/book/2019/%D0%9C%D0%9C%D0%9C-%D0%A1%D1%82%D0%B5%D1%80%D0%BB%D0%B8%D0%B1%D0%B0%D1%88-2021-2.pdf#page=14)
- **Names and titles.** `Миллят → Millät` follows the Tatar publisher’s name `Милләт`. `Нязиф → Näzif` uses the front vowel also seen in `Нәзифә → Näzifä`. The angel’s name follows the written vowel in `Микяил → Mikäil` and `Микаил → Miqail`. [National Library of Tatarstan](https://kitap.tatar.ru/tt/ask_librarian/detail/396/) · [Bashkir name dictionary](https://kitaptar.bashkort.org/storage/books/SP9fz32TwDS5Coz89wd1GEsRF0vAwfzB09oVjhBv.pdf#page=189) · [Tatarstan Muslim Spiritual Directorate](https://dumrt.ru/netcat_files/557/751/DVM2020_03.pdf#page=6)

`Әбел-Галя → Äbel-Ğalä` uses `ля → lä`, supported by the spelling `Әбел-Галә` for the same Bulgar scholar. The source hyphen and capitalization carry through. [Фәнни Татарстан](https://ft.antat.ru/uploads/260805e99808b877a3-%D0%A4%D0%A2-2020-1_compressed.pdf#page=126)

The Arabic loan `голяма → ğoläma` (“scholars”) uses glide-free `ля → lä`, as supported by Tatar `голәма` and `голәмә` and Arabic `علماء` (*ʿulamāʾ*). Preserve the following vowel as written, as in `голямасының → ğolämasınıñ` and `голямәләре → ğolämäläre`. [Tatar–Russian dictionary](https://speak.tatar/ru/dict/tat-rus/galim-golama-iv/) · [Hans Wehr’s Arabic dictionary](https://kutub.nur.nu/Arabic-Language/Hans-Wehr.pdf#page=541)

In `хөкүмәтгяһларың → xökümätğählarıñ`, the Tatar rendering of the Persian place-forming element `-gāh` uses `гяһ → ğäh`. The attested Ottoman form `hükümetgâh` supports the reading without a glide. The same spelling appears in `караргяһы → qararğähı`. [Istanbul University study, p. 153](https://nek.istanbul.edu.tr/ekos/TEZ/ET004120.pdf#page=153) · [Encyclopaedia Iranica](https://www.iranicaonline.org/articles/gah/)

In the Arabic loan `бәлягать`, write `ля` as `lä` for the front vowel without a glide. This gives `бәлягате → bäläğate` and `өслүб-бәлягать → öslüb-bäläğat`. The source variant `бәлагать → bälağat` keeps its written `а`.

The Arabic loan `игълям → iğläm` (“announcement”) uses `ля → lä` without a glide and `гъ → ğ`. The dataset attests the capitalized form `Игълям → İğläm` in Ibn Qayyim’s book title. [Arabic–Tatar–Russian loanword dictionary](https://djvu.online/file/jusQ0nYXic3b1) · [Princeton manuscript catalogue](https://static-prod.lib.princeton.edu/scsites/arabic/Mach_Yahuda.pdf#page=94)

The Arabic loan `кәлям → käläm` (“speech” or “theology”) gives `кәляме → käläme`. In `калямне → kalämne`, we keep the loan’s `k` and glide-free `ля → lä`, along with the written first vowel `а`. The separate word `каләмне → qalämne` means “the pen.” [Tatar Academy dictionary](https://suzlek.antat.ru/text2.php?id=329172&kind=0&sourname=9) · [National Library of Tatarstan](https://kitap.tatar.ru/ru/ask_librarian/detail/396/)

The Arabic loan `хәляс → xäläs` also uses `ля → lä`. The Arabic source `خَلَاص` (*xalāṣ*, “deliverance”) supports the glide-free reading. Historical Tatar texts attest both `хәляс` and `хәлас`. The latter keeps its written `а` in `хәлас → xälas`. [Tatar archival edition](https://www.echovek.ru/ru/article/torle-zhmtdin-hlyas-itr) · [Möxämmädyar’s poems, note 86](https://speak.tatar/tt/lit/tat/text/shigyrlar-muhammadyar/) · [Birzeit University Arabic lexicon](https://sina.birzeit.edu/qabas/lemma/2021849500)

The source spelling `сягать → säğat` uses `я → ä` in the time expression `14 сягать 20 минутта`. The context identifies the Arabic loan `сәгать → säğat` (“hour”). [Tatar explanatory dictionary](https://speak.tatar/ru/dict/tat-tat/sagat-i/)

The historical source form `рәүҗият → räwciät` uses compact `ият → iät`. The initial `р` follows the corpus spelling, which could reflect a transcription of `зәүҗият` (“being spouses”). [Babiç’s attestation of `зәүҗият`](https://eusp.org/sites/default/files/archive/islamology/Sochinenya/%D0%A4%D0%B0%D1%82%D1%85%D0%B5%D0%BB%D0%BA%D0%B0%D0%B4%D1%8B%D0%B9%D1%80_%D0%91%D0%B0%D0%B1%D0%B8%D1%87._%D0%91%D0%BE%D1%80%D2%BB%D0%B0%D0%BD%D0%B5_%D1%82%D3%99%D2%AF%D2%BB%D0%B8%D0%B4_1968.pdf#page=20)

The Arabic name `Хәлляж → Xälläj` likewise uses `лля → llä`, as in `әл-Хәлляҗгә → äl-Xälläcgä`. The forms keep the source distinction between `ж → j` and `җ → c`. The variant `Халлаҗ` gives `Xallac`.

The Persian loan `сәркатип` (“secretary”) uses `k` across its spelling variants. The Tatar Academy’s etymological dictionary cites `сәр-катип` as an example of the `k` sound in Persian loans. Keep the written vowel and final consonant distinctions in `сәркатип → särkatip`, `сәркатибе → särkatibe`, `сәркятиб → särkätib`, and `сәркятип` or `сәркәтип → särkätip`. Here `я` represents `ä` without a glide. [Tatar Academy etymological dictionary](https://www.antat.ru/ru/iyli/publishing/book/2015/%D0%AD%D1%82%D0%B8%D0%BC%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9%20%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8C-1%20%D1%82%D0%BE%D0%BC.pdf#page=35)

The Arabic loan `кятиб → kätib` (“scribe”) shares the `kätib` stem with `сәркятиб → särkätib`. The same glide-free `ä` and initial `k` carry into `кятибләргә → kätiblärgä` and the poet’s name, as in `Кятибнең → Kätibneñ`. [Tuqay edition](https://tatarile.tatar/files/pdf/425dbdb0f264956b8bd66c4528792ffa.pdf#page=176) · [Tatarica](https://tatarica.org/tat/razdely/kultura/literatura/personalii/hisam-kyatib)

- `кямил → qämil` keeps `ä` in the historical form recorded by the Tatar etymological dictionary. The written `а` gives `камил → qamil` and `камиллек → qamillek`. [Tatar etymological dictionary](https://suzlek.antat.ru/about/Etim2015.pdf#page=9)
- `кяһин → qähin` (“priest” or “seer”) keeps the established Tatar stem through inflection, as in `кяһиннәрнең → qähinnärneñ`. Arabic `كَاهِن` (*kāhin*) confirms the source word. [Tatar religious history](https://dosya.erkammedya.com/ISLAMICPUBLISHING/DOKUMANLAR/KITAPLAR/kazan-tatar/kazan-tatarca-peygamberler-tarihi.pdf#page=79) · [Quranic Arabic Corpus](https://corpus.quran.com/qurandictionary.jsp?q=khn)
- `кяшки → qäşki` and `кашки → qaşki` preserve the vowel difference between two attested Tatar spellings of a Persian loan meaning “if only.” The corpus prints the two variants side by side. [Kazan Federal University study](https://dspace.kpfu.ru/xmlui/bitstream/handle/net/173321/tatar_literary_studies_90-2022.pdf#page=148)

Use `-kär` consistently across these word families, including the written variants with `-кяр` and `-карь`. Both `сәнгатькәр` and `сәнгатькяр` give `sänğatkär`. The forms `фидакяр`, `фидакәр`, and `фидакарь` give `fidakär`, including variants such as `фидакаръ` and `фидәкарь`. The forms `ядкяр`, `ядкәр`, `йәдкәр`, and `ядкарь` give `yädkär`. The same ending appears in `пәрһизкяр → pärhizkär`. Keep the written inflections and compound boundaries, as in `фидакарьлеге → fidakärlege` and `истәлек-ядкаремне → istälek-yädkäremne`. [Rakhimova’s study of Tatar word formation](https://kpfu.ru/portal/docs/F_1249440182/156_5_gum_7.pdf)

## When ц becomes s or ts

For adapted Tatar loans, §37 gives `s` at the beginning or end of a word and after a consonant, and `ts` between vowels. The dataset applies those positions within each reviewed stem, then carries its spelling through affixes. The automatic converter uses `ts` for unreviewed stems.

| Decision | Examples and reason |
|---|---|
| Apply position within the stem | `цирк → sirk`, `станция → stansiä`, `позиция → pozitsiä`, and `абзацын → abzasın`. Evaluate each `ц` separately in `концентрация → konsentratsiä`. In `оцинкланган → osinklanğan`, the prefix leaves the `s` of `цинк → sink` intact. |
| Distinguish Tatar usage from quoted usage | The Tatar unit `центнер → sentner` has `s`, while the Russian quotation `15-18 центнеров с гектара` uses `tsentnerov`. Short Russian glosses explaining Tatar text follow the adapted-loan rule for `ц`, as in `бәя (цена) → bäyä (sena)`. |
| Recover the full word in shortened compounds | The retained `ц` is intervocalic in `специальный` and follows `н` in `концентрационный`. This gives `спецвагон → spetsvagon` and `концлагерь → konslagerʼ`. Each shortened compound uses its verified expansion. The borrowed `блиц-` stem keeps its audible `ts`, as in `блиц-сорауларга → blits-sorawlarğa`. |
| Keep or combine adjacent letters | `цц` gives one `ts` in `пицца → pitsa`, `Ниццада → Nitsada`, and the retained typo `инвестицция → investitsiä`. The positional rule gives `сц → ss` in `дисциплина → dissiplina`. The established `сценарий → senariy` uses a single `s`. When `цс` contributes `ts` and `s`, keep `tss` in `Спецстрой → Spetsstroy`. |
| Resolve positions left open by the draft | The dataset uses `s` after a vowel and before a consonant in the lexical spellings `плацдарм → plasdarm` and `полицмейстер → polismeyster`. Dialect transcriptions keep `ts` where the source records that sound, as in `целтәр → tseltär`. |

The company name `Монолитспецсервис → Monolitspetsservis` stays joined as printed. At the first boundary, the final `t` of `Monolit` meets the initial `s` of `spets`. At the second, the `ts` of `spets` meets the initial `s` of `servis`, giving `tss`.

The historical county name `Бельцский → Belʼtsskiy` keeps `ts` from the place-name stem and `s` from `-ский`. Writing `tss` preserves the distinction between `Бельцский`, attested in the 1940 law, and the spelling `Бельцкий`. [1940 newspaper printing of the law](https://electro.nekrasovka.ru/books/6149471/pages/1)

## Names and places

For Charles de Gaulle, `Голль → Goll` and `Голльга → Gollğa` preserve the doubled `лл` and use the same apostrophe-free stem. The separate particle stays lowercase in `де Голль → de Goll`. [Élysée biography](https://www.elysee.fr/charles-de-gaulle) · [Académie française](https://www.academie-francaise.fr/nicolas-e-france)

For the physicist `Роальд Сәгъдиев → Roald Säğdiev`, the University of Maryland’s spelling `Roald Sagdeev` supports `Roald` without an apostrophe. The Tatar Encyclopedia identifies `Сәгъдиев` as the Tatar form of the surname, and the dataset carries `Säğdiev` through Tatar endings, as in `Сәгъдиевкә → Säğdievkä`. [University of Maryland](https://www.umdphysics.umd.edu/directory/faculty/emeritus.html?start=5) · [Tatar Encyclopedia, p. 188](https://tatarica.org/application/files/6917/1775/9004/TE-rus-5.pdf#page=188)

Keep a recognizable stem across feminine forms, Tatar endings, and compounds. Use the name’s origin and context to choose its spelling, as in `Кави → Qawi`, `Егоров → Yegorov`, and `Галиев → Ğaliev` with `Галиева → Ğalieva` and `Галиевләр → Ğalievlär`.

The Tatar ethnonym `калмык → qalmıq` uses `q` for both consonants and preserves the written `ы` as `ı`. Historical sources document the ethnonym in Volga Turkic, which supports the Tatar reading in `калмыклар → qalmıqlar` and `Калмыкстаны → Qalmıqstanı`. The Russian-form administrative name `Калмыкия → Kalmıkiä` and surnames such as `Калмыков → Kalmıkov` keep their established `k` spellings. [Drëmov, p. 98](https://www.drevnyaya.ru/vyp/2014_3/part_13.pdf#page=1) · [*Kalmyk Identity in Historical Perspective*](https://doi.org/10.30965/23761202-20220017)

Context distinguishes Kazakhs from Cossacks when the source writes `казак`. Use `qazaq` for Kazakhs in `казакъ → qazaq` and `казаклар → qazaqlar` in a list of nationalities. This matches the Kazakh self-name `қазақ → qazaq`. Use `kazak` for Cossacks, as in `казаклар → kazaklar` and `Дон казагы → Don kazagı`. The source variant `казахлар` keeps its written `х`, giving `qazaxlar`. The place name `Казаклар` gives `Kazaklar`. [Tatar explanatory dictionary](https://speak.tatar/en/dict/tat-tat/qazak/) · [Tatarica on the Don Cossacks](https://tatarica.org/tat/razdely/istoriya/srednie-veka/znachimye-sobytiya/1670-1671-ellardagy-krstiyannr-kuzgalyshy) · [Kazakh ensemble Turan’s *Qazaq Eli*](https://www.youtube.com/watch?v=ornQ6f6hNF8)

### Soft signs in names and places

Use the apostrophe `ʼ` where `ь` marks a soft consonant and the Latin spelling would otherwise lose that cue. This applies to people and places alike. Section 35 marks soft consonants after back vowels in Russian loans and gives `Польша → Polʼşa` and `Харьков → Xarʼkov` as examples. The dataset uses the same cue in `Ольга → Olʼga` and `Севастополь → Sevastopolʼ`. Carry the mark through consonant-initial suffixes, as in `Севастопольдә → Sevastopolʼdä` (§57). The draft omits the mark before a front-vowel-initial suffix, as in `rolendä` alongside `rolʼdä`.

The same rule applies to `нь` in names converted from Russian transcriptions of Mandarin. The Palladius system writes a syllable-final Mandarin `-n` as `нь` and `-ng` as `н`. Keep that written distinction in Zamanalif, as in `Чэнь → Çenʼ`, `Синьпин → Sinʼpin`, `Энь-лай → Enʼ-lay`, and `Шаньдун → Şanʼdun`. [Palladius correspondence table](https://aclanthology.org/www.mt-archive.info/10/AMTA-2012-Young.pdf#page=1)

Before a vowel, a separating `ь` can also signal a glide. In reviewed personal names we use `y` on its own when the glide is the cue we want to carry over, as in `Илья → İlya`, `Васильевич → Vasilyeviç`, and `Соловьёв → Solovyov`. For `ьи` we use `yi` in people’s names and place names, as in `Массильи → Massilyi`, `Ильинка → İlyinka`, and `Марьино → Maryino`. We use `yo` for separating `ьо` in reviewed names such as `Мурильо → Murilyo`, `Хейньоки → Xeynyoki`, and `Шильон → Şilyon`. Section 33 gives the general rule for audible `y`. These spellings make the glide explicit and leave consonant softness implicit. Use the same stem in related personal and place names, as in `Ульянов-Ленин → Ulyanov-Lenin` and `Ульяновск → Ulyanovsk`, or `Васильев → Vasilyev` and `Васильево → Vasilyevo`. Apply this distinction to each sign in a name. In `Козьмодемьянск → Kozʼmodemyansk`, `ʼ` marks the soft `з` and `y` carries the glide after `м`. In `Юрьев-Польский → Yuryev-Polʼskiy`, `y` carries the first glide and `ʼ` marks the non-separating `ль` in the second part. We write separating `ью` with `yu`, as in `Нью-Йорк → Nyu-York`, which also appears in §44. In `Наньюань → Nanyuanʼ`, the final apostrophe marks the separate, non-separating `нь`. The draft’s `talʼyan` (§35) shows that the draft sometimes writes both cues. [Reference draft](docs/Latin%20grafikas%C4%B1%20nigezend%C3%A4%20tatar%20alfavit%C4%B1n%20tor%C4%B1zu%20tur%C4%B1nda.pdf)

A documented Latin spelling or an established original-language transcription can guide the choice of stem. Examples include `Голль → Goll`, `Роальд → Roald`, and `Энгельс → Engels`. Established Tatar stems can also omit the sign, as in `Гыйльмиев → Ğıylmiev`. The printed apostrophe in `d'Artanyan` and the hamza in `Luʼeyi` have their own functions.

### Other name conventions

The calligrapher’s name uses the stem `Näqqaş` for both `Нәккаш` and `Нәкъкаш`. The latter spelling and the museum’s Latin form *Naqqash* support the doubled `q`. This keeps the name recognizable across source variants and case endings, as in `Нәккашның → Näqqaşnıñ` and `Нәккашка → Näqqaşqa`. [Tatarica](https://tatarica.org/tat/razdely/kultura/iskusstvo/izobrazitelnoe-iskusstvo-i-dpi/personalii/nkkash-nip) · [World Calligraphy Museum](https://www.calligraphy-museum.com/en/participants/ru/Nazip_Ismagilov)

The historical place names `Бьярмия → Biarmia` and `Бьярмланд → Bjarmaland` use their attested Latin spellings. Tatar endings attach to the historical stem in `Бьярмияне → Biarmiane` and `Бьярмиянеке → Biarmianeke`, retaining the `-ia` of `Biarmia`. [Tatarica](https://tatarica.org/ru/razdely/istoriya/srednie-veka/biarmiya) · [Jackson, *Bjarmaland*](https://www.cambridge.org/core/books/abs/eastern-europe-in-icelandic-sagas/bjarmaland/33CE416380B1F9421896AB7DED4CDB44)

For the Turkish writer Namık Kemal, `Кямал → Kemal` follows his published Turkish name. The other corpus spelling, `Кемал-ның → Kemal-nıñ`, uses the same stem and preserves the written hyphen. [Turkish Historical Society catalogue](https://kutuphane.ttk.gov.tr/search?field=author&pageSize=50&query=Nam%C4%B1k+Kemal.&sort=sort_title+desc)

For the writer Ркаил Зәйдулла, use `Ркаил → Rkail` with the `k` used on his official site. The same stem takes Tatar case endings, as in `Ркаилнең → Rkailneñ`. [Writer’s official site](https://rkail-zaydulla.tatar/)

For the historian Альта Мәхмүтова, use `Альта → Alta` without an apostrophe, following her Latin-script author credit in *Tatarica*. The origin of her given name is uncertain, so the dataset follows the published spelling. [Tatarica, p. 176](https://kpfu.ru/portal/docs/F_1262969984/Tatarika_12_1__2019.pdf)

Use `Вәдим → Vädim` and `Вадим → Vadim`. The story *Күпер* consistently spells the first name `Вәдим`, including in inflected forms, so the conversion preserves the written `ә` as `ä`. The association with the Russian given name `Вадим` supports initial `V` in both forms. [Published story](https://madanizhomga.ru/news/dbi-skhif/axtam-zaripov-kuper) · [Speak Tatar author profile](https://speak.tatar/en/lit/tat/author/vadim-faruar-uly-yslametdin/)

For Dwight Eisenhower, `Эйзенхауэр → Eisenhower` uses the documented Latin spelling so readers can recognize the surname. Tatar case endings attach to that stem, as in `Эйзенхауэрның → Eisenhowernıñ`. The decree’s all-caps form gives `ЭЙЗЕНХАУЭРНЫ → EISENHOWERNI`. [U.S. National Archives](https://www.archives.gov/nhprc/projects/catalog/dwight-eisenhower)

For the French general who signed the June 1940 armistice on France’s behalf, `Хюнтцигер → Huntziger` follows the spelling in the French military archives so readers can identify him. [French military archives, armistice records](https://www.servicehistorique.sga.defense.gouv.fr/ark/1105838)

**Russified surnames.** Preserve the written surname form so readers can recognize it and distinguish it from the corresponding Tatar spelling. Following §33, use `ya` after a consonant in Russified forms such as `Гилязев → Gilyazev` and `Гилязова → Gilyazova`. A form written with the Tatar stem follows its own spelling, as in `Гыйләҗевнең → Ğıyläcevneñ`. An attached Tatar suffix follows Tatar rules, as in `Гилязовага → Gilyazovağa`.

We follow the attested Tatar spelling `Яушевлар → Yawşevlar`. Here `w` represents the vowel-like glide in the name stem and `v` belongs to `-ev`. Both written suffix variants carry the same stem, as in `Яушевларның → Yawşevlarnıñ` and `Яушевләрнең → Yawşevlärneñ`. [Yaushev family history](https://yaushevfamily.wordpress.com/%D0%BE-%D1%8F%D1%83%D1%88%D0%B5%D0%B2%D1%8B%D1%85-about-the-yaushev-family/)

Keep the written `ү` as `ü` in `Рәүф → Räüf`, a spelling attested in Burbiel’s Tatar grammar. Compound names retain `räüf`, as in `Гаптерәүф → Ğapteräüf` and `Габдрәүф → Ğabdräüf`. The written variant `Рауф` gives `Rauf`. [Burbiel’s grammar, §444](https://ibtrussia.org/sites/default/files/files/TTR_Gram_R_web.pdf)

Keep `u` in `Гатаулла → Ğataulla`, following the published transcription of the Tatar given name. The derived surnames share that stem, as in `Гатауллин → Ğataullin`, `Гатауллина → Ğataullina`, and `Гатауллинның → Ğataullinnıñ`. [Kazan Federal University dissertation, p. 48](https://dspace.kpfu.ru/xmlui/bitstream/handle/net/91929/070423_d.pdf) · [Tatar Academy study of surname formation](https://antat.ru/tt/iyli/publishing/book/%D0%A5%D0%B0%D0%B7%D0%B8%D0%B5%D0%B2%D0%B0-2018.pdf)

The Azerbaijani surname `Azərtürk` informs `Азертюрк → Azertürk`. We use the original surname’s `ü` and final `k`, and keep the source Cyrillic `е` as `e`. [Tariyel Azərtürk’s byline](https://www.elibrary.az/docs/qazet/qzt2024_4425.pdf)

The Uzbek surname `Alaviya` informs `Алявия → Aläviya`. We retain the Tatar form’s front vowel `ä` and the Uzbek surname’s `v` and `-iya`. The Tatar genitive attaches to that stem in `Алявиянең → Aläviyaneñ`. [Tashkent State University of Uzbek Language and Literature proceedings](https://conferences.tsuull.uz/index.php/conferences/article/download/400/398)

In `д'Артаньян → d'Artanyan` and `д'Артаньянның → d'Artanyannıñ`, the straight apostrophe comes from the printed name. The stem `Artanyan` follows the reference draft (§76, note 4), with `y` marking the glide in `нья`. A printed apostrophe also marks the suffix boundary in `EMSD'та → EMSD'ta`. When a printed apostrophe substitutes for Cyrillic `ъ`, as in `об'ектларын → obyektların`, the target writes the glide as `y`. [Reference draft](docs/Latin%20grafikas%C4%B1%20nigezend%C3%A4%20tatar%20alfavit%C4%B1n%20tor%C4%9F%C4%B1zu%20tur%C4%B1nda.pdf)

For the Uzbek city and historical khanate, `Хива → Xiva` follows the city’s official Uzbek Latin spelling. The same stem takes Tatar suffixes, as in `хивалы → xivalı`. [Xiva city administration](https://gov.uz/oz/xivashahar/pages/about)

Use the established Tatar name `Qırım` for the Crimean peninsula, including where the source writes `Крым`. The wartime text uses the Russian name `СТАРЫЙ КРЫМ` for the settlement near Mariupol. In that name, `КРЫМНЫ → KRIMNI` preserves the written stem and transliterates the attached Tatar suffix `-ны`. [Tatarica](https://tatarica.org/tat/razdely/istoriya/srednie-veka/gosudarstva/kyrym-hanlygy) · [History of the newspaper *Qırım*](https://ppu.gov.ua/en/press-center/35-rokiv-tomu-7-lypnia-1989-roku-vyyshov-pershyy-nomer-krymskotatarskoi-hazety-k-r-m-qirim/) · [Mariupol State University map report, p. 155](https://mu.edu.ua/storage/MSU/pages/museum/archaeological_expedition/%D0%97%D0%B2%D1%96%D1%82%20%D0%B7%20%D1%80%D0%BE%D0%B7%D0%B2%D1%96%D0%B4%D0%BA%D0%B8-2021.pdf#page=155)

For the Kazanka tributary, `Нокса → Noksa` preserves the spelling used in the corpus, the Tatarstan place-name register, and Tatar-language reference works. The origin of the river name is uncertain, so we use the attested spelling as the basis for conversion. [Tatarstan place-name register](https://toponym.antat.ru/toponym/1476) · [Tatarica](https://tatarica.org/tat/razdely/priroda/gidrograficheskaya-set/reki/noksa)

For the Omsk district name `Колосау → Kolosaw`, we treat the final `ау` as a glide sequence, following the draft’s `тау → taw` example (§31). The Omsk Tatar press attests `Колосау` in writing. The corpus also uses `Колосовка → Kolosovka` in references to the same district. [Omsk Tatar newspaper](https://tatar-congress.org/wp-content/uploads/2016/02/Tatarskiy-Mir.pdf#page=2) · [Azatlıq](https://www.azatliq.org/a/24975027.html)

The administrative spelling `Елаур` gives `Yılaur`, with the written `у` retained as `u`. The local school also writes `Елаур` on its Tatar page, while the place-name register gives `Ялаур` as the Tatar name. The dataset follows the form used in the source documents. [Official school page](https://edu.tatar.ru/nurlat/elaursch/elaursch/info) · [Tatarstan place-name register](https://fpd.tatarstan.ru/file/fpd/File/%D0%9D%D1%83%D1%80%D0%BB%D0%B0%D1%82%D1%81%D0%BA%D0%B8%D0%B9%20%D1%80%D0%B0%D0%B9%D0%BE%D0%BD.%20%D0%9D%D1%83%D1%80%D0%BB%D0%B0%D1%82%20%D1%80%D0%B0%D0%B9%D0%BE%D0%BD%D1%8B.pdf)

- **`ия` in names.** Compact `iä` gives `Гафият → Ğafiät` and preserves the source vowels in `Бахтияр → Baxtiär` and `Бәхтияр → Bäxtiär`. Compact `ia` reflects back `a` in `Нияз → Niaz` and `Рияз → Riaz`. The established `Даниял → Daniyäl` uses `iyä`, while the published spelling of `Данияр → Daniyar` supports `iya`. The Cyrillic place name `Кемиярви → Kemiyarvi` also keeps `iya`. The city’s Finnish spelling is *Kemijärvi*. [Kazan Federal University proceedings](https://kpfu.ru/staff_files/F_778481143/MAT_EDU_.2023.pdf#page=142) · [City of Kemijärvi](https://kemijarvi.fi/en/city-and-administration/information-about-kemijarvi/)
- **`ц` in names.** Borrowed names generally keep `ts`, including after a consonant, so readers can identify the name and distinguish `ц` from `с`. Examples include `Цветаев → Tsvetayev`, `Казанцев → Kazantsev`, and `Ямал-Ненец → Yamal-Nenets` (draft `Nenes`, §80). In `Кратц → Krats`, Cyrillic `тц` represents a single `ts` sound. Established forms such as `Франция → Fransiä` retain their `s`. We use `Gers` for the surname `Герц` and `gers` for the unit, keeping their shared stem.
- **`ка` in names.** Write `ka` when it belongs to the place name, as in `Цыбулевка → Tsıbulyovka` and `Демидовка → Demidovka`. In the corpus contexts `Козинцевка → Kozintsevqa` and `Киевка → Kievqa`, `-ка` is a Tatar dative suffix attached to the name.
- **Tatar dative `-ка`.** Write `-qa` after both Tatar and borrowed stems, as in `Ринатка → Rinatqa`, `судка → sudqa`, and `банкка → bankqa`. This keeps the dative suffix visible and preserves the stem-final `k` in `bank`. The draft’s §58 prescribes `-ka` after loan stems ending in `k` or `g`. Russian word endings keep `ka`, as in `заявка → zayavka`.

## Abbreviations and symbols

Preserve the identity and casing of the abbreviated stem through Tatar endings. For example, `КДУ` (Казан дәүләт университеты) gives `QDU`, and `КДУның → QDUnıñ`. Other Tatar initialisms include `КФҮ → KFÜ` and `ҖЧҖ → CÇC`. Official Latin acronyms or brand spellings can supply the stem, as in `ЮНЕСКОның → UNESCOnıñ` and `ЕлАЗ → ElAZ`.

Use `QAİ` when `КАИ` stands for Tatar `Казан авиация институты` (*Qazan aviatsiä institutı*), as in `КАИда → QAİda` and `КДТУ-КАИ → QDTU-QAİ`. Use `KAİ` in Russian contexts, where `Казанский авиационный институт` starts with `K`. The dotted `İ` represents Cyrillic `И` in both forms. The undotted `I` in the university’s English branding `KAI` would map to `Ы` under ordinary Zamanalif rules. [Tatarstan heritage committee](https://okn.tatarstan.ru/tat/index.htm/news/2380336.htm) · [University diploma supplement](https://kai.ru/documents/10181/10591466/diploma_supl_sample.pdf/9c8dd1d2-1ee9-47ce-8020-5c2c2d6afb3d?version=1.0#page=3)

For the Moscow hockey club, use `ЦСКА → CSKA`. The established Latin acronym used by the league and the international federation makes the club recognizable and takes precedence over the general `ЦС → TSS` mapping. [KHL club profile](https://en.khl.ru/clubs/cska/) · [IIHF roster](https://stats.iihf.com/Hydra/132/IHM1320RUS_32E_2_0.pdf)

| Convention | Forms in the dataset |
|---|---|
| Initial `Е → E` in administrative identifiers | `ЕГИССО → EGISSO`, `ЕГИСТ → EGIST`, `ЕГРИП → EGRIP`, `ЕГРН → EGRN`, `ЕГРП → EGRP`, `ЕГРЮЛ → EGRUL`, `ЕПГУ → EPGU`. The stems stay consistent in `ЕГИСТа → EGISTa` and `ЕГРИПка → EGRIPqa`. |
| Uppercase `Ц → TS` within initialisms | `МФЦ → MFTS`, `ТЭЦ → TETS`, `ЦК → TSK`, `ЦКС → TSKS`, `ЦВР → TSVR`, `ВЦИК → VTSİK`, `ЦНИИгеолнеруд → TSNİİgeolnerud`, `ТатЦИК → TatTSİK`, `ЦОДны → TSODnı`. In `МФЦга → MFTSğa` and `ЦКлары → TSKları`, the suffix stays lowercase. The model identifier is `Ц20 → Ts20`. |
| Uppercase `ЦС → TSS` | `ВЦСПС → VTSSPS`, `ВЦСПСның → VTSSPSnıñ`, `ЦСУ → TSSU`, `КЦСР → KTSSR`. Both source letters contribute to the Latin stem. |
| Uppercase `Я → YA` and `Ю → YU` within initialisms | `КамгэсЗЯБ → KamgesZYAB`, `ЯАЖнең → YAAJneñ`, `ЯАҖнә → YAACnä`, `ЮМРның → YUMRnıñ`. |
| Context-specific symbols and short forms | The `s` of the expanded word carries into `150 ц → 150 s` (centner), `50 Гц → 50 Gs` (hertz), and `ц/б → s/b` (cement concrete). Price labels use the initial `s` of `цена → sena`, giving `Сбц → Sbs` and `РЦ → RS`. |

### Islamic honorifics

The Latin text keeps each source form’s dots, spaces, and parentheses. The blessing for Muhammad appears as `с.г.в. → s.ğ.w.`, `с. г. в. → s. ğ. w.`, `сгв → sğw`, `с.г.с. → s.ğ.s.`, and `сагв. → sağw.`. Both four-letter spellings, `с.г.в.с.` and `с.г.у.с.`, give `s.ğ.w.s.`. Tatar endings stay outside the parentheses, as in `(с.г.в.)нең → (s.ğ.w.)neñ`. [Миллият сүзлеге](https://kazanutlary.ru/images/uploads/ckeditor/pdf/5f1dc303af351_2004_5.pdf#page=173) · [Published use of сагв.](https://dosya.erkammedya.com/ISLAMICPUBLISHING/KITAPLAR/kazan-tatar/kazan-tatarca-52-hutbe.pdf#page=171)

The Arabic blessing ligature `ﷺ` is preserved as a symbol. The honorific `г.с. → ğ.s.` abbreviates `галәйһиссәләм` (“peace be upon him”), as in `Гайсә (г.с.) → Ğaysä (ğ.s.)`. [Миллият сүзлеге](https://kazanutlary.ru/images/uploads/ckeditor/pdf/5f1dc2c81aaef_2004_1.pdf#page=173)

For the wider mapping and additional notation examples, see the [annotator reference](docs/zamanalif_conversion_rules.md).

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

Targets generally keep the source’s punctuation, whitespace, digits, and case, even in joins such as `иде.Сөекле → ide.Söyekle`. Ordinary typos remain as realistic source noise, as in `коорупциягә → koorupsiägä`. Source edits are reserved for clear artifacts that would teach the wrong mapping. The chemical symbol `pH` uses Latin letters on both sides when printed with Cyrillic lookalikes `рН`. Scientific symbols can also take their conventional Latin form in the target while the source stays as printed, as in `37 °С → 37 °C`.

| Feature | Dataset convention and motivation |
|---|---|
| Separators and doubled letters | Keep the written boundaries in `2нче → 2nçe`, `2-нче → 2-nçe`, `2 нче → 2 nçe`, and `съездда → syezdda` (§§58, 65, 69). Preserve the double consonant in `металл → metall` and `металллы → metalllı`. Doubled `ц` follows the separate rule below. |
| Written `ы` and `ый` | Use `ı` and `ıy` to keep source `й` visible, including in `музыка → muzıka` (draft `muzıyka`, §33). Keep `шағыyr`, `ictimağıy`, and `möstäqıyl` across their word families, including `мөстәкыйльлек → möstäqıyllek` (draft `şağir`, `ictimaği`, and `möstäqil`, §§39, 75). |
| Mixed vowel harmony | Keep written `а` and `ә` distinct, as in `үзидарә → üzidarä` and `үзидәрә → üzidärä`. The same principle gives `сәламәт → sälamät` and `гамәлгә → ğamälgä` (draft `sälämät` and `ğämälgä`, §39 and closing note). |
| Soft sign | Use the modifier letter `ʼ` for `ь` in most Russian loans and names (`автомобиль → avtomobilʼ`, `Нью-Йорк → Nʼyu-York`). The draft uses the apostrophe more selectively (§35). Some established Tatar stems omit the written soft sign, as in `Гыйльмиев → Ğıylmiev` and `мөстәкыйль → möstäqıyl`. |
| Months and city endings | Apply the ordinary rules to the written forms. This gives `гыйнвар → ğıynwar`, `июнь → iyunʼ`, and `сентябрь → sentyabrʼ` (draft `ğinwar`, `iyün`, `sentäbr`, §40). Preserve `-ск` and `-ски` as written, as in `Томск → Tomsk` and `Томскида → Tomskida` (§62). |

In the `әүвәл` family, we keep the written `ү` visible as `ü`, as in `әүвәл → äüwäl` and `әүвәлгеләрнең → äüwälgelärneñ`. The source variant `әввәлге → äwwälge` keeps its written double `в`.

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
| Arabic names | `Луэйи → Luʼeyi`, `Люьлюьә → Lyuʼlyuʼä`. [Ibn Hisham’s biography](https://ablibrary.net/book_content/b/2978/95) · [Al-Maqdisi’s biography](https://www.darulkutub.co/pages/updatecounter.php?action=download&item_id=554) |

Quran spellings preserve the written vowel and retain the name’s `q` and hamza, as in `Коръән → Qorʼän`, `Куръән → Qurʼän`, and `Көрьән → Qörʼän`. Context identifies the signless `Көрән → Qörʼän`. The color word `көрән` is `körän`.

Arabic quotations retain hamza where the original confirms it. Examples include `әсʻәлүкә → äsʼälükä`, `җәләʻә → cäläʼä`, `зәәъикат → zääʼiqat`, and `ләһүәлбәләъүл → lähüälbäläʼül`. [Quran 3:185](https://quran.com/ali-imran/185) · [Quran 37:106](https://quran.com/as-saffat/106)

The paired names `Яэҗүҗ → Yäʼcüc` and `Мәэҗүҗ → Mäʼcüc` preserve hamza where the source writes `э`. The shorter spellings give `Яҗүҗ → Yäcüc` and `Мәҗүҗ → Mäcüc`.

## е, ё, and vowel sequences

Use `e`, `ye`, or `yı` according to the word, as in `белем → belem`, `егет → yeget`, and `ел → yıl`. A known Russian `ё` reading gives `yo` even when the source prints `е`. Examples include `шофёр → şofyor`, `зачет → zaçyot`, `актер → aktyor`, and `заем → zayom`.

- **`ие → ie`** follows §33 across native words, loans, and names. Compact spelling can still represent a glide in speech, as in `задание → zadanie`. Other examples are `тиеш → tieş` and `Вәлиевнең → Wälievneñ`. A written `й` stays visible in `бийер → biyer`. The `ё` reading accounts for `приемник → priyomnik`.
- **Plain `e` after a vowel** reflects the glide-free reading in the stems of `проект → proekt`, `проекция → proeksiä`, and `траекториясен → traektoriäsen`. It carries through compounds and inflections. In `проектируемых → proektiruyemıx`, the ending has its own `ye`. The `е` in `поезд → poyezd` likewise has a glide. [Russian Language Institute, §3](https://oross.ruslang.ru/paragraph/3)

### How ия changes with the stem and context

**Use `-iä` at the end of a Tatar stem**, including loans and country names. It carries into Tatar endings, as in `Россия → Rossiä`, `академиясе → akademiäse`, and `модернизацияләү → modernizatsiäläw`. The same convention applies across a printed break, as in `энциклопе- дияләргә → ensiklope- diälärgä`.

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

Use `ä` when the Tatar reading has a front vowel without a glide, as in `кяфер → qäfer`, `инкяр → inqär`, and `әфкярыны → äfqärını`. Keep `y` where it is pronounced, as in `сәяхәт → säyäxät`. The draft leaves these loanword readings to its general pronunciation principles (§§2, 20, 33, 39). We decide by word family because loan origin alone cannot establish whether a glide is present. Latin `q` can directly precede `ä`, so forms such as `qäfer` represent both sounds without adding a glide.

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

## Names and places

Keep a recognizable stem across feminine forms, Tatar endings, and compounds. Use the name’s origin and context to choose its spelling, as in `Кави → Qawi`, `Егоров → Yegorov`, and `Галиев → Ğaliev` with `Галиева → Ğalieva` and `Галиевләр → Ğalievlär`.

**Russified surnames.** Preserve the written surname form so readers can recognize it and distinguish it from the corresponding Tatar spelling. Following §33, use `ya` after a consonant in Russified forms such as `Гилязев → Gilyazev` and `Гилязова → Gilyazova`. A form written with the Tatar stem follows its own spelling, as in `Гыйләҗевнең → Ğıyläcevneñ`. An attached Tatar suffix follows Tatar rules, as in `Гилязовага → Gilyazovağa`.

We follow the attested Tatar spelling `Яушевлар → Yawşevlar`. Here `w` represents the vowel-like glide in the name stem and `v` belongs to `-ev`. Both written suffix variants carry the same stem, as in `Яушевларның → Yawşevlarnıñ` and `Яушевләрнең → Yawşevlärneñ`. [Yaushev family history](https://yaushevfamily.wordpress.com/%D0%BE-%D1%8F%D1%83%D1%88%D0%B5%D0%B2%D1%8B%D1%85-about-the-yaushev-family/)

- **`ия` in names.** Compact `iä` gives `Гафият → Ğafiät` and preserves the source vowels in `Бахтияр → Baxtiär` and `Бәхтияр → Bäxtiär`. Compact `ia` reflects back `a` in `Нияз → Niaz` and `Рияз → Riaz`. The established `Даниял → Daniyäl` uses `iyä`, while the published spelling of `Данияр → Daniyar` supports `iya`. The Cyrillic place name `Кемиярви → Kemiyarvi` also keeps `iya`. The city’s Finnish spelling is *Kemijärvi*. [Kazan Federal University proceedings](https://kpfu.ru/staff_files/F_778481143/MAT_EDU_.2023.pdf#page=142) · [City of Kemijärvi](https://kemijarvi.fi/en/city-and-administration/information-about-kemijarvi/)
- **`ц` in names.** Borrowed names generally keep `ts`, including after a consonant, so readers can identify the name and distinguish `ц` from `с`. Examples include `Цветаев → Tsvetayev`, `Казанцев → Kazantsev`, and `Ямал-Ненец → Yamal-Nenets` (draft `Nenes`, §80). In `Кратц → Krats`, Cyrillic `тц` represents a single `ts` sound. Established forms such as `Франция → Fransiä` retain their `s`. We use `Gers` for the surname `Герц` and `gers` for the unit, keeping their shared stem.
- **`ка` in names.** Write `ka` when it belongs to the place name, as in `Цыбулевка → Tsıbulyovka` and `Демидовка → Demidovka`. In the corpus contexts `Козинцевка → Kozintsevqa` and `Киевка → Kievqa`, `-ка` is a Tatar dative suffix attached to the name.

## Abbreviations and symbols

Preserve the identity and casing of the abbreviated stem through Tatar endings. For example, `КДУ` (Казан дәүләт университеты) gives `QDU`, and `КДУның → QDUnıñ`. Other Tatar initialisms include `КФҮ → KFÜ` and `ҖЧҖ → CÇC`. Official Latin acronyms or brand spellings can supply the stem, as in `ЮНЕСКОның → UNESCOnıñ` and `ЕлАЗ → ElAZ`.

| Convention | Forms in the dataset |
|---|---|
| Initial `Е → E` in administrative identifiers | `ЕГИССО → EGISSO`, `ЕГИСТ → EGIST`, `ЕГРИП → EGRIP`, `ЕГРН → EGRN`, `ЕГРП → EGRP`, `ЕГРЮЛ → EGRUL`, `ЕПГУ → EPGU`. The stems stay consistent in `ЕГИСТа → EGISTa` and `ЕГРИПка → EGRIPqa`. |
| Uppercase `Ц → TS` within initialisms | `МФЦ → MFTS`, `ТЭЦ → TETS`, `ЦК → TSK`, `ЦКС → TSKS`, `ЦВР → TSVR`, `ВЦИК → VTSİK`, `ЦНИИгеолнеруд → TSNİİgeolnerud`, `ТатЦИК → TatTSİK`, `ЦОДны → TSODnı`. In `МФЦга → MFTSğa` and `ЦКлары → TSKları`, the suffix stays lowercase. The model identifier is `Ц20 → Ts20`. |
| Uppercase `ЦС → TSS` | `ВЦСПС → VTSSPS`, `ВЦСПСның → VTSSPSnıñ`, `ЦСУ → TSSU`, `КЦСР → KTSSR`, `ЦСКА → TSSKA`. Both source letters contribute to the Latin stem. |
| Uppercase `Я → YA` and `Ю → YU` within initialisms | `КамгэсЗЯБ → KamgesZYAB`, `ЯАЖнең → YAAJneñ`, `ЯАҖнә → YAACnä`, `ЮМРның → YUMRnıñ`. |
| Context-specific symbols and short forms | The `s` of the expanded word carries into `150 ц → 150 s` (centner), `50 Гц → 50 Gs` (hertz), and `ц/б → s/b` (cement concrete). Price labels use the initial `s` of `цена → sena`, giving `Сбц → Sbs` and `РЦ → RS`. |

For the wider mapping and additional notation examples, see the [annotator reference](docs/zamanalif_conversion_rules.md).

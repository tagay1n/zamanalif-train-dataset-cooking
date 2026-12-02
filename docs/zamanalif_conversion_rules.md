# Zamanalif Conversion Rules for Annotators

This document summarizes the conversion rules currently used for Tatar
Cyrillic to Zamanalif annotation work. It is intended as a practical reference
for Label Studio annotators.

The automatic conversion shown in Label Studio is only a suggestion. Review it
especially carefully when the word contains conditional letters or when Gemini
marked the word as a Russian/Russian-international loanword (`RL`) or unknown
(`U`).

## Conversion Decision Types

The pipeline distinguishes four cases:

- **deterministic conversion**: one mechanical Zamanalif output;
- **convention choice**: multiple accepted writing policies, represented by DSL;
- **lexical choice**: one correct result for a word after origin and identity are
  known, resolved by Project 1 review;
- **contextual homonym**: conversion depends on sentence meaning, deferred to
  Project 2.

Converter uncertainty is not an accepted variant. It must remain a review item.

Stem-final Cyrillic `ия` follows the reference PDF as `iä`, as in
`орфография -> orfografiä`, `Россия -> Rossiä`, and `академиясе -> akademiäse`.
Written endings are preserved. Internal sequences such as `әдәбият -> ädäbiyat`
use their lexical spelling. Russian `я` after a consonant follows the separate
rule illustrated by `Таня -> Tanya`.

Following §33 of the reference PDF, write Cyrillic `ие` as `ie`, as in
`тиеш -> tieş`, `Нуриев -> Nuriev`, and `Дмитриевка -> Dmitrievka`.
The stems in `проект -> proekt`, `проекция -> proeksiä`, and
`траектория -> traektoriä` use plain `e` across inflections and compounds.
`E_GLIDE` is only retained to read and resolve legacy stored reviews; it is not
an active DSL choice or Label Studio project for new annotation tasks.

Rule and option names are stable API identifiers. DSL choices cover only the
substring that differs.

DSL is never part of the model-training target. The final training exporter
resolves every choice through a registered default or explicit CLI policy and
rejects output in which DSL delimiters remain.

## Zamanalif Alphabet and Unicode

Use real Unicode Zamanalif Latin characters:

```text
a b c ç d e f g ğ h i ı j k l m n ñ o ö p q r s ş t u ü v w x y z
A B C Ç D E F G Ğ H İ I J K L M N Ñ O Ö P Q R S Ş T U Ü V W X Y Z
```

Important Unicode caveats:

- `ı` is Latin small dotless i, U+0131.
- `İ` is Latin capital I with dot, U+0130.
- `ş`, `ç`, `ğ`, `ñ`, `ä`, `ö`, `ü` must be Latin letters, not Cyrillic
  lookalikes.

Final training-target validation checks Unicode Cyrillic letters and Cyrillic
combining marks beyond the Tatar alphabet, including `Қ`, `І`, `ғ`, and `ѵ`.
Any remaining such character blocks export until its conversion is reviewed;
validation does not replace it or change the source. The existing standalone
`ъ`/`ь` letter-reference exceptions remain allowed. Valid Zamanalif letters
and Greek/math notation retain their existing handling.

## Roman Numeral Literals in Sentence Export

Canonical multi-character Roman numerals containing Ukrainian `І` (U+0406),
or Cyrillic `Х` (U+0425) mixed with Latin Roman letters, use ASCII Roman
letters in training targets and corpus projections: `ХІХ -> XIX`,
`ХХІ -> XXI`, `ІІ -> II`, and `ХХIХ -> XXIX`. Roman `I` stays ASCII `I`,
distinct from the phonetic conversion of Tatar `И` to `İ`.

Isolated Ukrainian `І` used as a Roman or scientific literal likewise becomes
ASCII `I`, and the historical fractional notation `ІІ1/2` becomes `II1/2`.
Initial-like `І.` forms and foreign letters embedded in ordinary words remain
unchanged pending separate review. Ordinary Tatar `И -> İ` is unaffected.

Four exact contexts also convert damaged numeral glyphs: `ІЇ -> II` in
the brigade list, `Ѵ -> V` in the conference title and agreement section, and
`XXѴ -> XXV` in the October Revolution anniversary. Other occurrences of
these glyphs retain their existing handling.

Century ranges before `гасыр` or `йөз` use Latin Roman numerals at both
ends, including endpoints written only with Cyrillic `Х`. Examples include
`ХІХ-ХХ → XIX-XX` and `ІХ–Х → IX–X`. The written dash and spacing are preserved.

This is a derived conversion view. Stored source sentences, annotation tokens,
origins and reviews remain intact. Numerals are recognized across annotation
boundaries, including unannotated literal gaps. Quotes, spacing and punctuation
are preserved. Other single-character numerals, pure Cyrillic `Х`-only sequences,
malformed Roman spellings, ordinary words and name initials keep their existing
handling.

## Celsius Unit Literals in Sentence Export

The Celsius unit `°С` containing Cyrillic capital `С` becomes Latin `°C`
in training targets and corpus projections. Existing Latin `°C` stays intact.
Both source spellings remain as written; numbers, whitespace, annotation tokens,
origins and reviews are preserved. This rule works across annotation boundaries
and unannotated literal gaps, like the Roman numeral projection above.

Ordinary Tatar `С -> S` is unaffected. Geographic abbreviations `С.Ш.`/`С.ш.`,
embedded letters and lowercase `с` do not qualify for this unit rule.

Metre measurements use the Latin symbol `m` when a number is followed by
whitespace and a standalone, undotted `м`. For example, `550 м` becomes
`550 m` and `0,3 м` becomes `0,3 m`. The source and spacing are preserved.

The reviewed chemical formulas use Latin element symbols in the conversion
view: `НСІ -> HCl` after `хлороводород`, and `$СО_2$ -> $CO_2$`,
`$СО$ -> $CO$`, `$Н_2СО_3$ -> $H_2CO_3$`, and `$СаСО_3$ -> $CaCO_3$`.
The stored source, math delimiters, subscripts, and offsets stay intact.

Six reviewed math expressions likewise use Latin variables: `$М_1$` and
`$М_2$` use `M`, `$у = kx + b$` and `$у = kx$` use `y`, and
`$х^2$` and `$x, y, 3xy, -5х²$` use `x` for the Cyrillic `х`.
Other symbols and spacing remain as written.

In the reviewed column descriptions, the Cyrillic column labels `А`, `В`,
`С`, and `Е` use Latin `A`, `B`, `C`, and `E`. The magnetic induction passage
uses Latin `B` for the vector, as in its formula. The cost calculation
`10 кеше х 2 500 сум` uses Latin `x` for the multiplication marker.

In the reviewed addresses, house-number suffixes use `А → A`, `а → a`,
`В → V`, and `в → v`. The slash in `47/а → 47/a` and the dots in
`25А.й. → 25A.y.` are preserved. The `й.` abbreviates `йорт`.

The reviewed list labels `а)` and `б)` use Latin `a)` and `b)` at the start
of a line or after a colon or semicolon. The rule also covers labels at the
start of a line after a dash or opening quote, such as `— д)` and `"е)`,
and inline labels followed by a dash after a colon or semicolon, such as
`а —` and `б –`. Quoted point labels such as `«б» пунктчасында` follow the
same rule. In those contexts, `в -> v`,
`г -> g`, `д -> d`, `е -> e`, `ж -> j`, `з -> z`, `и -> i`, `р -> r`,
and `һ -> h` also preserve label identity. The source, punctuation, spacing,
and offsets remain intact.

Figure panel letters use the same mapping in references such as
`(рәс. 103, б) → (räs. 103, b)` and `(рәс. 111, а, б) → (räs. 111, a, b)`.

Table row headings use `п/п → p/p` after `№`, `N`, or `No`, keeping the
written number marker, slash, and spacing.

In references to numbered orders, `пр` uses `pr`, as in `344/пр → 344/pr`
and `66/2-пр → 66/2-pr`. The written digits, slashes, and hyphens are preserved.
The reviewed tariff decision numbers use `кс → ks` and `тэ → te`, as in
`№ 10-171/кс → № 10-171/ks` and `№ 5-53/тэ → № 5-53/te`.
Decree numbers retain their prefix order, as in `ПУ-1129 → PU-1129` and
`УП-572 → UP-572`.
The reviewed document identifiers use `ММВ-7-6/529 → MMV-7-6/529`,
`ФС77-60244 → FS77-60244`, and `П/103 → P/103`.
The same treatment applies to `№ММВ-7-8 / 164 @ → №MMV-7-8 / 164 @`,
`УЛ-1821 → UL-1821`, `УП-21 → UP-21`, and `ПГ-5 → PG-5`.
The reviewed transport references use `М-7 → M-7`, `Р-239 → R-239`,
and `ДТ-54 → DT-54`. The road classification `Іб-техник` becomes
`Ib-texnik` in the reviewed reference.
The reviewed planning and zoning codes use `Ж1 → J1`, `Д1 → D1`, and
`П4 → P4`, preserving the digits and adjoining punctuation.
Form and reporting labels use `Т-2 → T-2`, `П2.2 → P2.2`, `А1 → A1`,
`В → V`, and `В1 → V1` in their reviewed contexts.
The same letter mapping applies to reviewed list items with unusual
punctuation and to quoted sequences of legal subparagraphs. Other reviewed
references include `39й. → 39y.`, `з/у 64Е → z/u 64E`, `К1 → K1`,
`1.5 п.да → 1.5 p.da`, and `3.5. п. → 3.5. p.`. The digits, spacing, and
punctuation are preserved.

In the reviewed technical passages, use `1 м² → 1 m²`, `м.оз. → m.oz.`,
`Р≤0,6 → P≤0,6`, and `IIБ-III → IIB-III`. The multiplication sign in the
reviewed `графа` calculation uses `x`. The quoted grades `“2”ле` through
`“5”ле` followed by `куела` use the original quotes and the suffix `le`.
The closing braces of a TeX fraction numerator such as `\frac{OD_{540}}`
are part of the formula and are preserved in export.

The exact dotted abbreviations `Ф.И.О.` and `ш.т.п.` use `F.İ.O.` and
`ş.t.p.` in sentence export, preserving every written dot.

The standalone dotted abbreviation `һ.б.` uses `h.b.`, and `һ. б.` uses
`h. b.`. The conversion view preserves the dots and spacing whether the
letters are annotated as tokens or fall in a gap.

The honorific abbreviation `с.г.в.` uses `s.ğ.w.` from `салләллаһу галәйһи
вә сәлләм`, and `һ. ш. о.` uses `h. ş. o.` from `һәм шуңа охшашлар`.
Keep the written dots and spacing in either form. In `sent_006552`, the
ending in `(с.г.в.)нең` is annotated separately and renders as `(s.ğ.w.)neñ`.

Page references use `b.` in forms such as `(93 б.)` and `(б. 5–4а)`.
Bracketed citations follow the same rule, as in `[13, б. 114–115] →
[13, b. 114–115]` and `[17; 113-114б.] → [17; 113-114b.]`. Citations
with `шунда ук` also use `b.`. Combined volume and page references use
`t.` and `b.`, as in `(т. 1, б. 247) → (t. 1, b. 247)`.

The reviewed manuscript excerpts keep omission markers as `[lakuna]` from
`[лакуна]`. Their folio references use `16-2a` and `5–4a`, preserving the
numbers, punctuation, and written dashes.

The Russian year marker in `2017г.` uses Latin `g.`. A year marker before
a closing parenthesis remains undotted when written that way: `2023 г)`
becomes `2023 g)`.

## Reviewed Foreign-Letter Conjunction

The exact standalone source spelling `ћәм` renders as `häm`. This reviewed
conjunction contains foreign Cyrillic `ћ` in place of Tatar `һ`. Only the
derived conversion view replaces it with Latin `h`, preserving source offsets.
Stored source text, annotation tokens, origins and reviews remain unchanged.
This does not establish a general mapping for `ћ` in other words or names.

The separately reviewed name `Шићапова` in `sent_006932`, token 21, renders
as `Şihapova` through an occurrence-specific contextual review. Its source
spelling and `N` label remain unchanged. An exact occurrence spelling exception
allows this approved replacement of foreign `ћ` with Latin `h`; other spellings
and occurrences continue through ordinary validation.

## Uppercase Stems with Lowercase Endings

An initial run of at least two uppercase Cyrillic letters keeps uppercase Latin
stem letters before a lowercase ending: `АКШның -> AQŞnıñ`,
`СССРның -> SSSRnıñ`, `КПССның -> KPSSnıñ`, and
`ВЛКСМның -> VLKSMnıñ`. The ending stays lowercase. This also applies to
hyphen-separated components and uses normal Zamanalif capitalization,
including `i -> İ` and `ı -> I`.

This rule is limited to one-to-one stem mappings whose chosen Latin letters
already match the Cyrillic prefix. It changes only case, retaining spelling
choices such as `v/w`, `g/ğ` and `k/q`. Other mixed-case interiors
and prefixes containing multi-letter expansions remain for separate review.
Stored sources, annotation tokens, origins and reviews remain intact.

## Reviewed Mixed-Case Stems

The exact source stem `КамАЗ` retains the Latin case `KamAZ`, including forms
such as `КамАЗның -> KamAZnıñ`, `КамАЗлар -> KamAZlar` and
`КамАЗ-Капитал -> KamAZ-Kapital`. Quotes, hyphens and lowercase endings are
preserved. The rule applies only where the existing Latin stem is `kamaz`;
it does not choose new letters or change source text, tokens, origins or reviews.
Other source casing, such as `Камаз` or `КАМАЗ`, keeps its existing handling.

## Model Identifier Casing

The reviewed voltmeter model identifier `Ц20` is rendered `Ts20` in sentence
exports and corpus views. This is a casing convention for that exact identifier;
its digits, surrounding punctuation and stored source remain intact. Existing
case handling for other identifiers and all-capital words remains in effect.

## Reviewed Source-Preserving Sentence Repairs

The Project 59 surname reviews use `RL` for `галимовалардан -> ğalimovalardan`,
`галимовка -> ğalimovqa`, and `галимҗанованың -> ğalimcanovanıñ`, following the
reviewed surname forms `галимова`, `галимов`, and `галимҗанова`. The spelling
validator accepts these exact pairs with their Tatar endings.

The reviewed `шәркыятьче -> şärqıyätçe` stem also appears in Project 59 as
`шәркыять -> şärqıyät`, `шәркыятьчесе -> şärqıyätçese`, and
`галим-шәркыятче -> ğalim-şärqıyätçe`. The spelling validator accepts these
four exact pairs.

Literal dictionary spellings can retain an en dash `–` from the source. For
example, `иҗтимагый–сәяси -> ictimağıy–säyäsi` preserves the written separator.

Soft hyphens (`U+00AD`) between letters represent discretionary line breaks.
Training export's punctuation check accepts their omission in Zamanalif, as in
`дөнья\u00ADдан -> dönyadan`, while preserving the exact Cyrillic source.

Dotted initials joined to a name retain source capitalization and periods in
training export. Examples include `Ф.Ә.Ганиева -> F.Ä.Ğanieva`,
`К.Газим -> Q.Ğazim`, and `Х.Халиковның -> X.Xalikovnıñ`.

The reviewed `Ф.Г.Галимуллин -> F.Ğ.Ğalimullin` follows the existing
spellings of `Галимулла` and `Галимуллин`. Four reviewed company abbreviations
`ГАҖ` use `ĞAC` in their specific contexts. The inflected `ГАҖнең` uses
`ĞACneñ`, retaining the original uppercase stem and lowercase ending.

The joined source tokens `галәмин.Уәссаләтү` and `әҗмәгыйн.Бөтен` retain
their periods and following capitals as `ğalämin.Uässalätü` and
`äcmäğıyn.Böten`.

The reviewed joined forms retain their original boundaries and capital runs.
Training export renders `июнендәгеОАО -> iyünendägeOAO`,
`мөмкинГади -> mömkinĞadi`, `МӨХӘММӘДИЕВлар -> MÖXÄMMÄDİYEVlar`,
and `#ФәритЯхинныукыйбыз -> #FäritYäxinnıuqıybız`.

The spelling validator recognizes the reviewed stem `җинаять -> cinayät` and
the written variants `жинаять -> jinayät` and `җиңаять -> ciñayät`. The rest of
each word still follows the ordinary letter checks, including written endings.

The reviewed `җәмгыят -> cämğıyät` stem keeps dotless `ı` and `yä`. The spelling
validator also recognizes `жәмгыят -> jämğıyät`, `жҗәмгыят -> jcämğıyät`, and
the joined `хуҗалыкҗәмгыят -> xucalıqcämğıyät` stem. Each form retains the
consonants and endings written in the source.

Project 59 retains the reviewed second `q` and written `ә` in
`хәкыйкәт -> xäqıyqät` and `хәкыйкәтнең -> xäqıyqätneñ`. The spelling
validator accepts these two exact pairs.

The spelling validator recognizes the reviewed stem `риваят -> riwayät`,
including `риваяте -> riwayäte` and `риваятендә -> riwayätendä`. It checks
each ending against the corresponding source letters.

The spelling validator recognizes reviewed `кыяфәт -> qıyäfät`, including
`калып-кыяфәт` compounds, `шикаят -> şiqayät`, and the two written stems
`тәрәккыят` and `тәрәкъкыят` with `täräqqıyät`. It checks their endings against
the corresponding source letters.

The Project 59 number compounds retain the separate `yıl` and `yul`
components, for example `икееллыгы -> ikeyıllığı`,
`йөзъеллыкның -> yözyıllıqnıñ`, and `икеюллыкны -> ikeyullıqnı`. The spelling
validator accepts the eight exact reviews, including `жедееллыкта -> jedeyıllıqta`
with its written initial consonant.

The compact `ie` rule applies to reviewed surnames, including the Project 59
forms `шагалиев -> şağaliev` and `гарәфиева -> ğaräfieva`.

The spelling validator also accepts the reviewed `eye` in
`галеев -> ğaleyev`, `камбеева -> qambeyeva`, `кыдыкеева -> qıdıkeyeva`, and
`миргалеев -> mirğaleyev`.

Project 59 reviews retain surname-final `v` before the Tatar dative
`-ка -> -qa`, as in `искәндәровка -> iskändärovqa` and
`шәймиевка -> şäymievqa`. The spelling validator accepts the exact
reviewed pairs. It also accepts reviewed `v` before other Tatar endings,
as in `галиевне -> ğalievne` and `гариповларга -> ğaripovlarğa`.

The spelling validator accepts the 17 exact Project 59 reviews with
`-ayev` or `-ıyev`, including `Гыймаев -> Ğıymayev`,
`Капкаевның -> Qapqayevnıñ`, and `Сәгыевләр -> Säğıyevlär`.

Tatar contexts referring to the poet use `Тукаев -> Tuqayev` and
`Тукаевның -> Tuqayevnıñ` through contextual reviews. Other reviewed people
sharing the surname use `Tukayev` in their bare-surname occurrences. The Russian
quotation `Габдуллы Тукая` uses `Tukaya` for `Тукая`. The three Project 59
submissions retain `tuqayevağa`, `tuqayevqa`, and `tuqayevlarnıñ`.

The reviewed stem `казыят -> qazıyät` is used in both the singular and forms
with endings, including `казыятләр -> qazıyätlär`.

Keep the written `ү` in the `әүвәл → äüwäl` family, including
`әүвәлгеләрнең → äüwälgelärneñ`. The same stem appears in the month name
`рабигыль-әүвәл → rabiğıl-äüwäl` and its joined form
`рабигыльәүвәл → rabiğıläüwäl`. The variant `әввәлге → äwwälge` keeps its
written double `в`.

The reviewed `тәүфикъ` and `тәүфыйк` stems use `täüf-`, as in `täüfiq`,
`täüfıyq`, `täüfiqqa`, and `täüfıyqsızlıqta`. Each form keeps the written
distinction between `и` and `ый` and its own ending.

The two written forms `фәүкылгадә` and `фәүкыльгадә` use the reviewed
spelling `fäüqılğadä`. The validator accepts that exact spelling for each.

The reviewed forms `тәсаувыр -> täsauwır` and `тәсаувыф -> täsauwıf`
render written `ув` as `uw`. The separate form `тәсаввыф -> täsawwıf`
renders written `вв` as `ww`.

In the two reviewed mixed-script forms `мəгарифен -> mäğarifen` and
`мөстəкыйль -> möstäqıyl`, Latin `ə` renders as `ä`, matching the reviewed
Cyrillic equivalents. The validator accepts each exact pair.

The reviewed `iğtibar` stem also appears with a soft sign or with neither
sign in `игьтибар -> iğtibar`, `игьтибарны -> iğtibarnı`, and
`игтибарлыкларын -> iğtibarlıqların`. The validator accepts those exact pairs.

The reviewed `зачет -> zaçyot` reflects Russian `зачёт` in academic and
accounting contexts. The validator also accepts `зачет-ларга -> zaçyot-larğa`
with the written hyphen.

The stem in `дикъкать -> diqqat`, `диккатъ -> diqqat`, and `диккать -> diqqat`
keeps the written `а` as `a`, including in `дикъкатен -> diqqaten`.
The quoted spelling `диккәт -> dikkät` keeps its written `ә`.

The reviewed forms `еглавы -> yığlawı` and `еглаучыларны -> yığlawçılarnı`
use the `yığla-` stem from `еглаган -> yığlağan`. The validator accepts both
exact pairs.

The five reviewed `Жаек` and `Җаек` family forms retain `q` in the stem.
`Жаек -> Jayıq`, `Жаек-Идел -> Jayıq-İdel`, and `Җаектагы -> Cayıqtağı`
follow the earlier reviews `Җаек -> Cayıq` and `Жаекта -> Jayıqta`.
The dative forms are `Жаекка -> Jayıqqa` and `Җаекка -> Cayıqqa`.

The `шагыйрь` family uses `şağıyr` throughout to preserve written `ый`.
This gives `шагыйре -> şağıyre`, `шагыйрь-шагыйрәләр -> şağıyr-şağıyrälär`,
and `Шагыйрьҗан -> Şağıyrcan`.

The reviewed form `хосусыятьләре -> xosusıyätläre` uses `-ıyät-`, as in
`җәмгыять -> cämğıyät`. The validator accepts this exact pair.

The reviewed forms `жөнгыятьне -> jönğıyätne`,
`муаффәкыятьсез -> muaffäqıyätsez`, and `табигыят -> tabiğıyät` also
use `-ıyät-`. The validator accepts those exact pairs.

The reviewed form `кярханәләрен -> qärxanälären` retains `qär`.
Both `сәнгатькәр` and `сәнгатькяр` use the stem `sänğatkär`, as in
`сәнгатькярләребез -> sänğatkärlärebez` and
`сәнгатькәрләреннән -> sänğatkärlärennän`.
The `фидакяр`, `фидакәр`, and `фидакарь` variants share `fidakär`, including
`фидакярлекләр -> fidakärleklär`. The `ядкяр`, `ядкәр`, `йәдкәр`, and
`ядкарь` variants share `yädkär`. The reviewed historical word
`пәрһизкяр` uses `pärhizkär`.

The reviewed names `Гаптерәүф -> Ğapteräüf` and `Гауни -> Ğauni` retain
`äü` and `au`, respectively. The validator accepts those exact pairs.

The reviews `калямне -> kalämne`, `Тәгаля -> Täğalä`, and
`Әбел-Галя -> Äbel-Ğalä` use `lä` for written `ля`. The validator accepts
these exact pairs. The earlier `кәлям` review uses `käläm`, matching
`кәляме -> käläme`.

The reviewed forms `Мүгькыйл -> Müğqıyl`, `мәгьсуд -> mäğsud`, and
`Рафигь -> Rafiğ` use `ğ` for written `гь`. The validator accepts these exact
pairs.

The reviewed forms `кагидәләрен -> qağidälären` and
`кагидәсен -> qağidäsen` share the `qağidä-` stem with written `и`.
The validator accepts both exact pairs.

The reviewed forms `Ниязкол -> Niyazqol`, `Ниязколый -> Niyazqolıy`, and
`Ниязкулидан -> Niyazqulidan` share `Niyaz-` and preserve the written
`-кол` and `-кули` distinction. The validator accepts those exact pairs.

The reviewed forms `саеккан -> sayıqqan` and
`Әгъгләмовның -> Äğğlämovnıñ` retain the doubled consonants. The validator
accepts both exact pairs.

The joined forms `Эсләкавыл -> Esläkawıl` and `Үрнәкавыл -> Ürnäkawıl`
retain the final `k` of the village names and the written join before `awıl`.
The validator accepts both exact pairs.

The exact compound reviews `кирәкяраклары -> kiräkyaraqları` and
`истәлек-ядкаремне -> istälek-yädkäremne` follow the written word boundaries.

The reviewed forms `Сергачка -> Sergaçqa` and `хокуки -> xoquqi` preserve
the stems `Sergaç` and `xoquq` and their written endings. The validator
accepts both exact pairs.

The reviewed `Илялова -> İlälova` and `мөляеманә -> möläyemanä` forms
also use `lä` for written `ля`. The validator accepts both exact pairs.

The reviewed names `Мәрьям -> Märyäm` and `Мәрьямбану -> Märyämbanu` share
`Märyäm-`, as in `Мәрьямбикә`. The reviewed `Мәүликов -> Mäwlikov` matches
the Latin spelling of `Мәвликов`. The validator accepts these exact pairs.

The reviewed surnames `Галимзянов -> Ğalimzyanov` and
`Иштиряков -> İştiräkov` retain the reviewed `-zyanov` ending and the `k`
of the earlier `Иштирәков` forms, respectively. The validator accepts both
exact pairs.

The reviewed sound imitation `мияу-мияу -> miyaw-miyaw` uses `aw` in both
parts. The validator accepts this exact compound.

The validator accepts `Гатауллинның -> Ğataullinnıñ`,
`Гафиятуллиннан -> Ğafiyatullinnan`, `Корганбековның -> Qorğanbekovnıñ`,
and `Доерфер -> Doerfer` as exact surname reviews.

The exact reviews `кадаʻүк -> qadaʼük`, `сәг.кадәр -> säğ.qadär`, and
`сәнгатьҝә -> sänğatkä` preserve the original source forms and use the
standard hamza mark, written dot, and contextual `k`, respectively.

The validator accepts `дәгваларын -> däğwaların`,
`мөстәкыйльлегебезне -> möstäqıyllegebezne`, and `тирәякта -> tiräyaqta`.
Each follows earlier reviewed spellings and preserves the written endings
and boundaries.

The paper stem follows the reference PDF as `qäğäz`, including in inflected and
hyphenated forms. The variants `кагаз` and `кагәз` use the same Latin stem.
The source token `Қәгазь` renders as `Qäğäz` through an offset-preserving
projection to `Кәгазь`. The source and preannotation in `sent_024416` and
`sent_005485` use the corrected `Җыелышта` and `җыелышы` and their existing
reviews `Cıyılışta` and `cıyılışı`.

The stem `фигыль` follows the reference PDF as `fiğel`, reflecting the
pronounced second-syllable `e`. This also applies to `фигыле → fiğele`,
`фигыльләр → fiğellär`, and `холык-фигыль → xolıq-fiğel`.

The stem `шигырь` likewise uses `şiğer` in `шигыре → şiğere`,
`шигырьләр → şiğerlär`, and `шигырь-поэма → şiğer-poema`.

The stem `мәшгуль` follows the reference PDF as `mäşğül`, including
`мәшгульлек → mäşğüllek`, `үзмәшгуль → üzmäşğül`, and the repeated source form
`үзмәшгулмәшгульләр → üzmäşğülmäşğüllär`.

The source and preannotation in `sent_018782` and `sent_024206` use
`күрсәтелә -> kürsätelä` and `меңьеллыкка -> meñyıllıqqa`, respectively.
The latter follows the reviewed stem `меңьеллык -> meñyıllıq`.

The related place names `Карамас-Пельга -> Qaramas-Pelʼga` and
`Баржы-Пельга -> Barjı-Pelʼga` both retain the written soft sign with `ʼ`.
The validator accepts both exact pairs.

The joined place name `Кошкиавыл -> Koşkiawıl` retains the reviewed component
spellings `Koşki` and `awıl` and the written boundary. In `sent_022606`,
the repaired `Корбангалиев` uses the reviewed family spelling `Qorbanğaliev`, and
the repaired `Курмаев` uses the occurrence spelling `Kurmayev`.

The full invocation `Әгууҙү -> Äğuuzü` in `sent_016121` keeps its written
source and is annotated as one token. The exact review permits `ҙ -> z`
in this spelling. In `sent_029514`, the clipped opening `к-көнбатыш` is
repaired to `көнбатыш -> könbatış` in both the source and token list.

The sample count label `с-алынган -> c-alınğan` treats `с` as a variable
in this exact spelling. The semiconductor passages in `sent_000592` and
`sent_014526` use Latin `n` and `p` in the source and token lists so training
output keeps the distinction in `n-tip`, `p-tip`, `n-tiptağı` and `p-tiptağı`.

The final Project 59 source repairs replace `узоклегендә` with
`үзәнлегендә -> üzänlegendä` in `sent_008331` and `исәбенка` with
`исәбеннән -> isäbennän` in `sent_025196`. The corresponding tokens are
repaired in place and use the ordinary conversion rules. The crop following
the `750 центнер` figure in `sent_025196` is not reconstructed.

The reviewed words `гаярь -> ğayär` and `гаять -> ğayät` start with `ğay-`,
as do the Project 59 forms `гаярьләренең -> ğayärläreneñ` and
`гаятьтән -> ğayättän`. The separate written forms `гаяр` and `гаят` keep their
reviewed `ğayar` and `ğayät` spellings.

Newly discovered ordinary word spellings follow the normal Label Studio review
workflow. Keep them pending until the existing annotation batches have been
returned and imported, then regenerate supplementary dictionary and contextual
batches using the resulting review state and family propagation. Do not approve
these spellings one by one in chat unless the user explicitly requests it.
Technical alignment and converter repairs remain separate discussion items.

The November 22, 2026 sentence audit keeps stored source text intact. Missing
annotation coverage is restored at the original offsets, and combined tokens
are split to retain source spaces and hyphens in the Latin output. Existing
origin labels are retained; contextual reviews move with their tokens without
changing their spelling, origin or timestamp.

Recovered endings after closing quotes retain the quote and the reviewed
stem. The written `»е` in `sent_000381` and `»ен` in `sent_001897` use `»e`
and `»en` as contextual endings.

Recovered endings after numbers preserve the written digits, spaces, percent
signs, and hyphens. Examples include `3 %тан -> 3 %tan`,
`2-3-нче -> 2-3-nçe`, `30%ыннан -> 30%ınnan`, and `1/I-на -> 1/I-na`.
The restored `ы` in `12,6%ы` and `26%ы` gives `12,6%ı` and `26%ı`.
The contextual ending in `13728енең` uses `eneñ`.

Restored initials use the established spelling for the same person when a
matching reviewed occurrence is available. For the reviewed `Ш. Қамал`
occurrence, the conversion uses the approved `Камал → Qamal` spelling.

The reviewed grammar examples preserve their notation. The possessive
endings `(-ы/-е; -сы/-се)` become `(-ı/-e; -sı/-se)`, and the dialect
diphthongs `-ай/-әй` become `-ay/-äy` in the examples describing them.
The reviewed consonant list `қ, ғ, х` uses `q, ğ, x`, and the dialect
suffix `-сығыз` uses `-sığız`. In the reviewed vowel example, `\]ө\]`
becomes `\]ö\]`, retaining the written brackets and backslashes.

The restored site name `Матбугат.ру -> Matbuğat.ru` is one token and retains
its dot. In `sent_024208`, the restored surname `Коршуновка -> Korşunovqa`
retains the Russian stem `Korşunov` and the Tatar dative ending `-qa`.

The restored tokens `Қыйммәтле`, `Қырым`, `руҳланган`, and `ОҚ` keep their
stored spelling. Their exact conversion views use `Кыйммәтле`, `Кырым`,
`рухланган`, and `ОК`, yielding `Qıymmätle`, `Qırım`, `ruxlanğan`, and `OK`.

The reviewed base word is `ярдәм -> yärdäm`, consistent with
`ярдәмендә -> yärdämendä`. This supersedes the older stored `yardäm` review.

The Russian book-title quotations in `sent_001395` use the reviewed spellings
`стать -> statʼ`, `вопросах -> voprosax` and `ответах -> otvetax`, all with
their previously approved `RL` origin. Source text and annotation tokens stay
unchanged; these approvals do not propagate to additional family members.

The restored native words `тормаганлыктан`, `баскычларда`, `акылыңа`,
`кысырлык`, `ышкырту` and `сыкрануларында` have the reviewed spellings
`tormağanlıqtan`, `basqıçlarda`, `aqılıña`, `qısırlıq`, `ışqırtu` and
`sıqranularında`, respectively. Their `N` origin and stored source forms remain
unchanged. These are exact dictionary approvals, without additional family
propagation.

The restored native forms `тоемчанлыгының -> toyımçanlığınıñ` and
`җинаятьләренә -> cinayätlärenä` follow the reviewed roots `тоем -> toyım`
and `җинаять -> cinayät`. The latter has an exact-word spelling-validation
exception for `cinayätlärenä`; it does not change the general `я` rule or
approve other family forms. Both source spellings and `N` labels are retained.

The remaining restored loanword reviews use `оговорки -> ogovorki` and
`заказчысына -> zakazçısına`, both with `RL` origin. The two `клубы` tokens in
`авыл клубы бинасы` in `sent_026053` (indices 33 and 42) use contextual
`klubı` with `RL` origin. The latter reviews apply only to those occurrences;
the existing homonym flags and all source text remain unchanged.

In the voltmeter instruction `sent_001132`, the two voltage abbreviations
`3–5 В` and `6 В` use contextual Latin `3–5 V` and `6 V`. The mixed-script
source word `плюcлы`, containing Latin `c`, has the contextual spelling
`plyuslı`, following `плюс -> plyus`. The source word and its `RL` label remain
unchanged; this does not establish a general replacement for Latin `c`.

The source typo `жҗиңүче` in `sent_019555` is retained and rendered `jciñüçe`,
including the initial `ж -> j`. Deferred abbreviation, initial and list-marker
groups remain pending separate decisions.

The source values in `sent_004001` were restored from `5000C`, `5,3- Ю"5`,
and `610"` to `500°C`, `5,3·10⁻⁵`, and `6·10⁻⁶` using a matching lab manual.
In the Latin output, the two sensitivities use `V/grad`. The reviewed loan
stem and Tatar dative in `градуска` render as `gradusqa`.
[Physics laboratory manual](https://studfile.net/preview/2030187/)

In `sent_009420`, the law number was restored to `45-ЗРТ` and uses `45-ZRT`
in Latin. In `sent_019331`, the corrected exam series `«С1, С2, С3, С4»`
uses the Latin task labels `«C1, C2, C3, C4»`.
[Tatarstan Ministry of Justice](https://minjust.tatarstan.ru/rus/file/pub/pub_1399413.pdf)
[2013 literature exam demo](https://storogovka-school.narod.ru/olderfiles/12/LI_DEMO_2013.pdf)

In `sent_012621`, the damaged percentage `810/0-ты` was restored as
`81%-ты` and converts to `81%-tı`. For parcel `16:16:320701:588` in
`sent_028862`, the stored `6г.` renders as `6g.`, preserving the original spacing.

The hourly unit in `sent_004241` was restored from `мкЗв/С` to `мкЗв/сәг.`.
Both radiation passages use `мкЗв/сәг. → mkZv/säğ.`. The activity unit in
`sent_013860` uses `200 Бк/куб. м → 200 Bk/kub. m`. Sentence export accepts
`проектлаганда → proektlağanda` and `нормативка → normativqa`.
[Parallel planning document](https://fs01.cap.ru/gov17/orgs/govid_72/mestnie_normativi_gradostroiteljnogo_proektirovaniya.pdf)

In `sent_003510`, the copper symbol was restored from `Си` to `Cu`. The
Latin output uses `(-855,0 kJ/mol $H_2$)` and `(919,5 kJ/mol Cu)`, keeping
the reported values, sign, and spacing. [IUPAC periodic table](https://iupac.org/what-we-do/periodic-table-of-elements/)

The contest formulas in `sent_003115` and `sent_012851` restore the Latin
index `ki` in `П(ПКОki)` and render as `P(PKOki)`. In `sent_019790`,
`Сд=Зф/Зп *100%` renders as `Sd=Zf/Zp *100%`. The restored payroll labels
in `sent_011911` use `FOT`, `O_d`, and `0,3 * O_d` on both sides. Export
accepts the existing `проектка → proektqa` and `окладка → okladqa` reviews.
[Contest rules](https://pravo.tatarstan.ru/file/npa/2021-03/743169/npa_743170.pdf) ·
[Payroll formula](https://pravo.tatarstan.ru/file/npa/2023-07/1232972/npa_1232973.pdf#page=4) ·
[Program evaluation formula](https://pravo.tatarstan.ru/rus/file/npa/2019-03/345056/npa_345057.pdf)

Live annotations, backups, Label Studio files and per-group audit reports remain
in the ignored local data directories. Git records the converter changes,
regression tests and reviewed rules; it excludes credentials and SQLite files.

## Usually Deterministic Mappings

These mappings normally do not need human review by themselves:

| Cyrillic | Zamanalif | Example |
| --- | --- | --- |
| А а | A a | азатлык -> azatlıq |
| Ә ә | Ä ä | әни -> äni |
| О о | O o | болыт -> bolıt |
| Ө ө | Ö ö | төтен -> töten |
| Ы ы | I ı | ылыс -> ılıs |
| Э э | E e | эт -> et |
| И и | İ i | китап -> kitap |
| Б б | B b | бабай -> babay |
| Җ җ | C c | җир -> cir |
| Ч ч | Ç ç | ачкыч -> açqıç |
| Д д | D d | давыл -> dawıl |
| Ф ф | F f | фонд -> fond |
| Һ һ | H h | шәһәр -> şähär |
| Ж ж | J j | журнал -> jurnal |
| Л л | L l | гөлләр -> göllär |
| М м | M m | малай -> malay |
| Н н | N n | төн -> tön |
| Ң ң | Ñ ñ | зәңгәр -> zäñgär |
| П п | P p | туп -> tup |
| Р р | R r | рәхәт -> räxät |
| С с | S s | мисал -> misal |
| Ш ш | Ş ş | буш -> buş |
| Т т | T t | тар -> tar |
| Х х | X x | хат -> xat |
| Й й | Y y | йокы -> yokı, ай -> ay |
| З з | Z z | зур -> zur |

## Conditional Letters

Conditional letters are a broad, inexpensive sentence-selection prefilter:

```text
У у, Ү ү, Г г, К к, В в, Я я, Ю ю, Е е, Ц ц
```

Words containing these letters deserve converter analysis:

- `в`: native `w`, loanword `v`.
- `г`: native front-vowel `g`, native back-vowel `ğ`, loanword `g`.
- `к`: native front-vowel `k`, native back-vowel `q`, loanword `k`.
- `у`: usually `u`; final native `ау/әү` may become `aw/äw`.
- `ү`: usually `ü`, but still reviewed because it interacts with harmony and
  nearby conditional letters.
- `я`: native back-vowel `ya`, native front-vowel `yä`, after `и` may be `a`
  or `ä`, loanword usually `ya`.
- `ю`: native back-vowel `yu`, native front-vowel `yü`, after `и` is `iü`,
  loanword usually `yu`.
- `е`: initial native back-vowel `yı`, initial native front-vowel `ye`,
  internal native after a consonant `e`, and after `и` plain `e` in both
  branches (`ие -> ie`). Review other loanword cases in context.
- `ц` defaults to `ts` and uses `s` in reviewed families, as in `цирк → sirk`
  and `станция → stansiä`. Both origin branches use these spellings. Consecutive
  `цц` collapses to one `ts`, as in `пицца → pitsa`. For a compound with
  `ц` in a shortened part, use the §37 spelling of that `ц` in the full word.
  For example, `спецвагон → spetsvagon` follows `специальный`, and
  `концлагерь → konslagerʼ` follows the first `ц` of `концентрационный`.
  When the two parts give adjacent `ts` and `s`, keep both as `tss`, as in
  `Спецстрой → Spetsstroy`.
  Each new compound of this kind requires maintainer approval.
- In Russian-origin words, ordinary `ь/ъ` becomes `ʼ`, consonant + `я/ю/ё`
  uses explicit `y`, `ье` becomes `ʼye`, `ъе` becomes `ye`, and `ьо` becomes
  `ʼo`. Russian-sign conversions are deterministic: `ʼyo` and omission are
  not alternatives.

This list does not determine Project 1 export. The word exporter computes both
the native and loanword conversion branches. A form needs dictionary review
only when those canonical DSL outputs differ or one branch is unavailable.
Identical branches are safe regardless of whether Gemini predicted `N`, `RL`,
or `U`.

## Deterministic Hamza Preservation

The converter preserves verified hamza positions as `ʼ` (U+02BC) in lexical
families, including suffix forms and individual hyphenated components.
Examples include `iʼtiläf`, `maʼmay`, `täʼmin`, `täʼsirendä`, `möʼmin`, `mäsʼälä`,
`mäsʼüliätne`, `cörʼät`, and `qorʼän`. The shared native and loanword rules
also preserve hamza in historical stems such as `мәэзүн`, `мәэмүн`, `мәэмүр`,
`мөәллиф`, `мөәссир`, and `тәэссорат`. Their verified spelling variants
retain the written vowels, as in `төэмин → töʼmin` and `мөэллифнең → möʼellifneñ`.

Both origin branches preserve hamza, although other letters can still depend
on origin (`коръән`: native `qorʼän`, loanword `korʼän`). Unknown-origin
annotation suggestions use those same branches. Hamza itself produces plain
text, never a DSL choice or a focused annotation project. The retired `HAMZA`
rule remains unsupported. This is a lexical allowlist; arbitrary Cyrillic
`э`, `ь`, or `ъ` does not establish a hamza position. Existing approved reviews
continue to take precedence over automatic conversion in training export.

The reviewed source variant `корьән` also retains the hamza in `qorʼän`,
`корьәнгә -> qorʼängä`, and `корьәндә -> qorʼändä`. The spelling validator
accepts these three exact pairs.

The variant `Көрьән → Qörʼän` preserves written `ө` and retains the Quran
name's initial `q` and hamza. In `sent_004569`, the signless `Көрән` also
names the Quran and uses `Qörʼän` through a contextual review.
The written `у` in `Куръән → Qurʼän` stays visible through endings,
including `тәҗгаләл-Куръәнә → täcğaläl-Qurʼänä`.

Reviews retain separators in printed breaks such as `тәэ-мин → täʼ-min`,
and a contextual review marks hamza on the first fragment where a page break
splits `тәэмин`. Verified historical titles use exact reviews, for example
`Миръател-әхлак → Mirʼatel-äxlaq`.

## Russian-Loan Review Cases

These cases are especially relevant for words marked by Gemini as `RL`:

- `ё` is not normalized to `е`; in Russian/Russian-through-Russian loanwords it
  becomes `yo`: `шофёр -> şofyor`.
- Cyrillic `ы` is always `ı`, including in Russian and Russian-through-Russian
  loanwords: `сыр -> sır`, `вышка -> vışka`, `музыка -> muzıka`. A written
  `ый` sequence remains `ıy`, as in `сыйр -> sıyr`.
- `ь` and `ъ` are not Zamanalif letters. In Russian loanwords with softened
  consonants after back vowels, apostrophe may be used. Use the Turkic-style
  modifier letter apostrophe `ʼ` (U+02BC), not ASCII `'` or curly `’`:
  `роль -> rolʼ`, `культура -> kulʼtura`.
- `щ` becomes `şç`.

## Vowel Harmony and Known Caveats

The exporter uses a simple vowel-harmony signal:

- front vowels: `ә е ө ү и`;
- back vowels: `а о у ы`;
- `mixed_front_back` means the normalized word has at least one front and one
  back vowel.

Project 1 routes native-labelled `N` mixed front/back vowel forms to catchall
when their branches differ or either branch is unavailable. Catchall shows a
preferred plain spelling even when the underlying suggestion has convention
choices. Forms whose branches agree convert automatically. Other unreviewed
forms remain blocked from training export until an approved spelling is stored.

Hyphenated components are converted separately, preventing vowel and lexical
context from leaking across the hyphen. Initial `е` uses nearby vowel context
when the remaining vowels are mixed. If a conditional letter still cannot be
resolved, the entire suggestion is unavailable: a letter is never silently
removed to produce a partial Latin spelling. Catchall allows a blank suggestion
and requires the annotator to enter a complete spelling.

Important caveats:

- Final native `[u]/[ü]` words like `бу`, `су`, `үсү` are written with `u/ü`,
  not final `w`. The `w` case is for forms such as verbal nouns after stems
  ending in `а/ә`: `җырлау -> cırlaw`, `сөйләү -> söyläw`.
- A perceived glide before a following vowel is likewise omitted under the
  reference PDF's economy principle: `баруы -> baruı`, `килүе -> kilüe`,
  `буа -> bua`, and `буын -> buın`.
- `g/ğ` and `k/q` cannot be decided only by front/back vowels in every word.
  Examples such as `гармун`, `гараж`, `вагон`, `кәгазь`, `кодрәт`, and `куәт`
  are why these letters remain dictionary-review targets.
- Arabic-Persian loans include lexical exceptions, so dictionary review is
  still useful even when the automatic suggestion looks plausible.
- Native mixed front/back words bypass lexical replacements that change their
  Latin vowel sequence: `гарәп -> ğaräp`, `сәгать -> säğat`,
  `җәмгыяте -> cämğıyate`. Contextual letter rules, verified hamza spellings,
  consonant corrections, surname conventions, and explicit review choices remain.
  This policy applies per hyphen component. Existing human reviews take precedence.

## Deliberately Excluded PDF Policies

The target dataset excludes deliberate vowel-harmony restoration for words
that are disharmonic in Cyrillic and phonetic lengthening of Cyrillic `ы` to
`ıy`. These are not registered DSL alternatives. Month spellings are reviewed
individually. January uses `гыйнвар → ğiynwar`, retaining the written glide
alongside the draft's `i`. The calendar forms `апрель → aprel`,
`июнь → iyün`, `июль → iyül`, `сентябрь → sentäbr`, `октябрь → oktäbr`,
`ноябрь → noyäbr`, and `декабрь → dekäbr` follow the draft. These stems carry
through written Tatar suffixes and month ranges, as in
`ноябрь-декабрь → noyäbr-dekäbr`.
Contextual reviews preserve `Oktyabrʼ` in names for the revolution, streets,
and organizations. The Russian date forms `сентября → sentyabrya`,
`октября → oktyabrya`, and `ноября → noyabrya` keep their Russian stems.
The historical and street name `Декабристлар → Dekabristlar` also keeps its
stem.

The generated PDF fixture still contains examples from both groups for audit
purposes. They must not be interpreted as the preferred dataset policy during
this transition.

## Reference Status

- The PDF is a rule reference, but some policies are intentionally excluded.
- ANTAT is evidence for another convention profile, not universal gold truth.
- A reference mismatch should become a reviewed rule, a documented exclusion,
  or an annotation decision. It should not automatically become a whole-word
  converter override.
- Exact-word converter overrides are intentionally avoided. New converter rules
  should prefer general context rules or reviewed stems; approved word-level
  results belong in the SQLite reviewed dictionary.

## Label Studio Project 1 Guidance

Project 1 is word dictionary review:

- annotate one normalized word form only once;
- review every native/loanword branch disagreement, without a frequency cutoff;
- never re-export a form already stored in `reviewed_words`;
- correct the suggested Zamanalif form when it is wrong;
- trust deterministic letters more than conditional letters;
- retain the exported Gemini origin prediction; dictionary annotators review
  only the proposed spelling or mark the word as a contextual homonym;
- for `U` words, prefer careful correction over guessing aggressively.

# High-confidence corrections for batches 11–15

[Review order](README.md) · [Original contexts and evidence](queue.tsv)

[C01](C01-applied.json), [C02](C02-applied.json), [C03](C03-applied.json), [C04](C04-applied.json), [C05](C05-applied.json), [C06](C06-applied.json), [C07](C07-applied.json), [C08](C08-applied.json), [C09](C09-applied.json), [C10](C10-applied.json), [C11](C11-applied.json), [C12](C12-applied.json), [C13](C13-applied.json), [C14](C14-applied.json) and [C15](C15-applied.json) have been applied in SQLite and code. The [verified release](C01-C15-release.json) includes [all 190 changes](C01-C15-substitutions.tsv). The current column refers to the pre-C01 export. The row and word links open the original batch findings. Word numbers are one-based. A multiword span uses its first word. An em dash in the proposal column means the reading remains open.

<a id="c01"></a>

## C01 · Dative -qa after personal names and a fortress name

**3 occurrences applied.** [Verified changes](C01-applied.json).

All three forms have a Tatar dative attached to a proper name. The [suffix rule](../../../DATASET_CARD.md#L102) follows §58. Borrowed stems ending in k or g take -ka. These stems end in ç, ts and v. The [name examples](../../../DATASET_CARD.md#L309) distinguish dative -qa from lexical -ка. Only the k in the suffix changes.

The [fortress name](https://ru.wikipedia.org/wiki/Осовец_(крепость)) ends at Осовец. In contrast, the whole name Острув-Мазовецка at row 876 includes ка. For the other two forms compare Ивановичка at 10,152 and Грызловка at 14,172. The [minister’s surname](https://edu.gov.ru/press/2090/ministrom-prosvescheniya-rossiyskoy-federacii-naznachen-ss-kravcov) appears without a suffix in row 19,560. Each of the three exact inflected forms occurs once in this export. There are no supplemental proposals in C01.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [11,183 · 3](../batch-12/findings.tsv#L59) | sent_011563 | <code>Максимовичка</code> | <code>Maksimoviçka</code> | <code>Maksimoviçqa</code> | Кононов Алексей Максимовичка<br>«Россия җыелма командалары спорт әзерлеге үзәге» федераль дәүләт<br>The athlete is the recipient. The dative follows patronymic -viç, as in Ивановичка at 10152 and Яковлевичка at 10773. The exception after a borrowed k or g does not apply. |
| [11,809 · 28](../batch-12/findings.tsv#L264) | sent_012194 | <code>Осовецка</code> | <code>Osovetska</code> | <code>Osovetsqa</code> | иткеч уңышка ирешә алмады, ә көчсез рус крепосте Осовецка Германиянең мактаулы «Берт»ларының — 42 сантиметрлы гаубицаларның тешләре үтмәде<br>Dative of Осовец in this Tatar clause. Final ts is followed by suffix qa, compare Kozintsevqa and the §58 restriction of ka to borrowed k or g. Unlike Острув-Мазовецка at 876, ка is outside the name. |
| [14,686 · 35](../batch-15/findings.tsv#L320) | sent_015089 | <code>Кравцовка</code> | <code>Kravtsovka</code> | <code>Kravtsovqa</code> | карау турында Россия Федерациясе Мәгариф министры С.С. Кравцовка Хабаровск крае Закон чыгару Думасының мөрәҗәгатен хупларга<br>The appeal is addressed to minister С.С. Кравцов, compare bare surname in 19560. Card Names and places applies dative qa after v as in Грызловка in 14172. Retain ts. |

<a id="c02"></a>

## C02 · Hectares in land records and area tables

**5 audit occurrences and 2 supplemental occurrences applied.** [Verified changes](C02-applied.json). [All seven positions](C02-comparison.tsv).

Each instance is a measure of land area. The abbreviation takes g from гектар, as in `gektar` at row 235 and `gektarğa` at 526. Compare the [unit examples](../../../DATASET_CARD.md#L404). Keep `ğa` in dative contexts such as the counting exercise at 15,878. The interleaved text at 18,271 does not establish a hectare unit. No change is proposed there. The two comparison rows below add no sentence coverage.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [13,061 · 27](../batch-14/findings.tsv#L31) | sent_013456 | <code>га</code> | <code>ğa</code> | <code>ga</code> | Сарман» АФ, «Туган як» АФ на гомуми мәйданы 18 702,4 га булган чикләре билгеләнмәгән авыл хуҗалыгы җирләрен 1 га өчен<br>Area 18 702,4 is measured in hectares. The expansion гектар gives g as in row 235, distinct from a dative ending. |
| [13,061 · 34](../batch-14/findings.tsv#L32) | sent_013456 | <code>га</code> | <code>ğa</code> | <code>ga</code> | мәйданы 18 702,4 га булган чикләре билгеләнмәгән авыл хуҗалыгы җирләрен 1 га өчен 48,0 сум аренда түләве белән арендага бирә, бу<br>Rent per hectare again uses the unit from гектар, as in row 235. Compare гектарга in 526 with separate g and ğ. |
| [14,930 · 16](../batch-15/findings.tsv#L458) | sent_015334 | <code>га</code> | <code>ğa</code> | <code>ga</code> | колхозлары саны 15 15 Орлыкчылык бригадалары саны 15 15 Орлыкчылык участоклары мәйданы (га) 1500 1500 Кукмара Орлыкчылык колхозлары саны 12 10 Орлыкчылык бригадалары саны 12 10 Орлыкчылык<br>Chistay plot area in hectares. The unit гектар takes g as in row 235, unlike the dative suffix. |
| [14,930 · 27](../batch-15/findings.tsv#L459) | sent_015334 | <code>га</code> | <code>ğa</code> | <code>ga</code> | колхозлары саны 12 10 Орлыкчылык бригадалары саны 12 10 Орлыкчылык участоклары мәйданы (га) 1200 1000 Арча Орлыкчылык колхозлары саны 10 8 Орлыкчылык бригадалары саны 10 8 Орлыкчылык<br>Kukmara plot area in hectares. Same expansion гектар as row 235. |
| [14,930 · 38](../batch-15/findings.tsv#L460) | sent_015334 | <code>га</code> | <code>ğa</code> | <code>ga</code> | колхозлары саны 10 8 Орлыкчылык бригадалары саны 10 8 Орлыкчылык участоклары мәйданы (га<br>Archa plot area in hectares. Same expansion гектар as row 235. |
| [18,314 · 35](../../../data/training.jsonl#L18314) | sent_018738 | `га` | `ğa` | `ga` | 1 миллион га мәйданда · Field area for snow retention. |
| [21,654 · 11](../../../data/training.jsonl#L21654) | sent_022089 | `га` | `ğa` | `ga` | 0,1475 га мәйданлы җир кишәрлеге · Land parcel area. |

<a id="c03"></a>

## C03 · Learned stems with ğ and the hamza in бинаән

**12 audit occurrences and 5 supplemental occurrences applied.** [Verified changes](C03-applied.json). [All exact forms](C03-comparison.tsv), including previously consistent spellings.

Preserve the printed Cyrillic, including иглан without ъ and мәгьлүм with ь. Use the same consonants as in the corresponding forms with ъ. In бинаән галәйһи the [historical phrase](https://etheses.durham.ac.uk/id/eprint/8088/1/8088_5088.PDF#page=118) places the hamza between the two vowels. The [card](../../../DATASET_CARD.md#reviewed-hamza-spellings) gives the spelling convention. The [commentary entry](https://quranpedia.net/book/2895) identifies Рифаги as الرفاعي. Use ğ for the г representing ʿayn.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [10,038 · 7](../batch-11/findings.tsv#L8) | sent_010402 | <code>гәләйһи</code> | <code>gäläyhi</code> | <code>ğäläyhi</code> | Әбу Хумәдәс-Сагиди (радыйаллаһуганһу) риваятендә пәйгамбәрнең (салләллаһу гәләйһи үә сәлләм) һәм сахәбәләрнең күбесенең намазын шул рәвештә<br>The blessing following пәйгамбәрнең has the same Arabic preposition as sent_002504 and sent_004254. Use ğ while preserving both printed front vowels. |
| [10,073 · 49](../batch-11/findings.tsv#L17) | sent_010437 | <code>гәзабын</code> | <code>gäzabın</code> | <code>ğäzabın</code> | әйтеп яшәве аңа файда бирмәс, әйт: "Көтегез Аллаһ гәзабын", – дип<br>Punishment from God is the same noun as гәзаб in sent_001760, with the ending -ын. The spelling variant with ә still takes ğ. |
| [10,090 · 19](../batch-11/findings.tsv#L19) | sent_010455 | <code>бинаән</code> | <code>binaän</code> | <code>binaʼän</code> | вәсвәсәләре минем каен атам табигатенә бик муафикъ төшеп, бинаән галәйһи, каен атам минем җәмәгатемне, үзем миһман¹⁰ булып<br>The connective бинаән галәйһи uses the same Arabic base as бинаән in sent_004007 and sent_005007. Preserve the hamza between a and ä. |
| [10,838 · 2](../batch-11/findings.tsv#L182) | sent_011212 | <code>Рифаги</code> | <code>Rifagi</code> | <code>Rifaği</code> | Имам Рифаги үзенең “Тәйсир әл-Гали әл-Кадыйр” тәфсирендә бу аятьне шулай<br>The named commentary identifies its author as الرفاعي. The г represents Arabic ʿayn as in the immediately following әл-Гали, not a stop. Keep the written vowels. |
| [11,223 · 13](../batch-12/findings.tsv#L71) | sent_011603 | <code>иглан</code> | <code>iglan</code> | <code>iğlan</code> | чагылдырып һәм үтәп, үз илләрендә Совет власте урнаштырылуын иглан иттеләр һәм Совет Литвасын, Латвиясен һәм Эстониясен, союзный<br>иглан иттеләр means proclaimed. The omission of ъ does not change the consonant of игълан. Match 901, 2443 and 2880. |
| [11,376 · 48](../batch-12/findings.tsv#L122) | sent_011757 | <code>иглан</code> | <code>iglan</code> | <code>iğlan</code> | да) берлектә „бердәмлекне" аякка бастыруда үзенең ышанганлыгы турында иглан итә<br>иглан итә is to announce, the same signless form as in 11223, 901, 2443 and 2880. Retain the ğ of игълан. |
| [11,712 · 10](../batch-12/findings.tsv#L235) | sent_012097 | <code>гәләйһиссәләм</code> | <code>gäläyhissäläm</code> | <code>ğäläyhissäläm</code> | ибн Әбү Гарзадан риваять ителә ки, Пәйгамбәребез Мөхәммәд гәләйһиссәләм әйтте: “...Пәйгамбәребез Мөхәммәд гәләйһиссәләм безнең тирәдән үтеп киткәндә<br>First blessing after Muhammad. Same Arabic preposition and Tatar formula as row 818 twice. Preserve written ä while matching initial ğ as in the abbreviated blessing. |
| [11,712 · 14](../batch-12/findings.tsv#L236) | sent_012097 | <code>гәләйһиссәләм</code> | <code>gäläyhissäläm</code> | <code>ğäläyhissäläm</code> | ителә ки, Пәйгамбәребез Мөхәммәд гәләйһиссәләм әйтте: “...Пәйгамбәребез Мөхәммәд гәләйһиссәләм безнең тирәдән үтеп киткәндә ошбу сүзләрне әйтте: "Сату<br>Repeated blessing within reported speech. Neither the person nor the formula changes. Compare row 818 and the shorter form in 10038. |
| [12,921 · 11](../batch-13/findings.tsv#L378) | sent_013315 | <code>мәгьлүм</code> | <code>mäglüm</code> | <code>mäğlüm</code> | Бәширова язучының чынбарлыкны сәнгатьчә иҗат итүнең үзенә генә мәгьлүм алымы булын әйтә: “Сәнгатьчелеккә ирешүдә авторның иң төп<br>Known to the writer alone. The substitution of ь for ъ in мәгълүм does not change ğ. Compare мәгьлүмати-методик in 3372, мәгьлүматны in 11201 and мәглүм in 3955. |
| [12,943 · 10](../batch-13/findings.tsv#L390) | sent_013337 | <code>иглан</code> | <code>iglan</code> | <code>iğlan</code> | Финляндиягә вагдә ителгән һәм җибәрелгән сугыш материалларының исемлеген иглан итте: 152 самолет вагдә ителгән, 101 самолет җибәрелгән; 223 орудие вагдә<br>The phrase иглан итте describes announcing the list. The missing ъ does not remove ğ from игълан. Compare 901, 2443, 2880 and findings 11223 and 11376. All five вагдә forms already have ğ. |
| [13,598 · 8](../batch-14/findings.tsv#L237) | sent_013995 | <code>гәләйһи</code> | <code>gäläyhi</code> | <code>ğäläyhi</code> | Габдуллаһ ибн Мәсгуд (радыйаллаһу ганһумә) Рәсүлүллаһның (салләллаһу гәләйһи үә сәлләм) үзенә шулай дип әйткәнлеген риваять иткән<br>Same blessing after Рәсүлүллаһ as in 746. Use the reviewed ğ with written ә, retaining үә as printed. Compare 10038. |
| [14,700 · 10](../batch-15/findings.tsv#L334) | sent_015103 | <code>иглан</code> | <code>iglan</code> | <code>iğlan</code> | генералларының һәм дипломатларының язышулары, алтынчы „Ак китап"та иглан ителгән хатлар, донесениеләр, телеграммалар СССР га каршы һөҗүм<br>Publication of letters has the same stem as иглан ителәләр in 2443 and иглан in 901 and 2880. Retain ğ even without ъ. |

**Five additional occurrences of the same verb outside batches 11–15.** These comparisons add no sentence coverage.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context |
|---|---|---|---|---|---|
| [17,883 · 22](../../../data/training.jsonl#L17883) | sent_018305 | `иглан` | `iglan` | `iğlan` | буенча 204 фәнни эш иглан итте; яшь терлекләрнең |
| [22,777 · 17](../../../data/training.jsonl#L22777) | sent_023217 | `иглан` | `iglan` | `iğlan` | үзләренең максатлары дип иглан итүләреннән генә дә |
| [24,085 · 35](../../../data/training.jsonl#L24085) | sent_024529 | `иглан` | `iglan` | `iğlan` | әйтелгән һәм политикасы иглан ителгән |
| [27,667 · 6](../../../data/training.jsonl#L27667) | sent_028115 | `иглан` | `iglan` | `iğlan` | демократик республикаларда тигезлек иглан ителүен күрәбез, ә |
| [28,525 · 1](../../../data/training.jsonl#L28525) | sent_028978 | `Иглан` | `İglan` | `İğlan` | Иглан ителгән документларның күрсәтүенчә |

<a id="c04"></a>

## C04 · Crying verbs, years and glides across breaks

**8 audit occurrences and 1 supplemental occurrence applied.** [Verified changes](C04-applied.json). [All nine positions](C04-comparison.tsv).

Use `yıl` in the century compound and `yığla-` for the older spelling of the crying verb. Compare йөзьеллык at 3,756 and еглавы at 10,883. The three soft hyphens between ә and ү at 13,578 have no phonetic value. The Tatar clipping Ауро- at 13,655 follows Ауропа at 2,144 and 7,358. Preserve all source characters.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [11,396 · 31](../batch-12/findings.tsv#L125) | sent_011777 | <code>йөзеллык</code> | <code>yözellıq</code> | <code>yözyıllıq</code> | гасыры итәргә кешелек цивилизациясенең акылы җитәрме, әллә бу йөзеллык та, алдагысы кебек үк, фаҗигаләр гасыры булырмы?—дигән<br>The century is йөз + еллык. A missing separator should not erase the second stem’s glide. Compare йөзьеллык at 3756 and 20307. Preserve the printed source. |
| [13,578 · 11](../batch-14/findings.tsv#L220) | sent_013975 | <code>дә&#173;ү&#173;лә&#173;ти</code> | <code>däüläti</code> | <code>däwläti</code> | за­кон үз кө­че­нә кер­гән­че бул­ган, 1991 ел­ның 1 ян­ва­ре­на ка­дәр­ге дә­ү­лә­ти со­ци­аль ими­ни­ят кер­тем­нә­ре, бер­дәм со­ци­аль са­лым­ны (кер­тем­не) һәм<br>The soft hyphen between ә and ү interrupts the glide of дәүләти. Compare 13078 and дәүләт in §31. Read through the discretionary break. |
| [13,578 · 28](../batch-14/findings.tsv#L221) | sent_013975 | <code>тү&#173;лә&#173;ү&#173;ләр</code> | <code>tüläülär</code> | <code>tüläwlär</code> | кай­бер эш­чән­лек төр­лә­ре өчен бер­дәм та­быш­ка йөк­лән­мә са­лым­ны тү­лә­ү­ләр шу­шы Фе­де­раль за­кон­ны кул­лан­ган­да Рос­сия Фе­де­ра­ци­я­се Пен­сия фон­ды­на<br>The split әү is the action noun ending of түләү before plural ләр. Compare 13085 and §31. |
| [13,578 · 39](../batch-14/findings.tsv#L222) | sent_013975 | <code>тү&#173;лә&#173;ү&#173;гә</code> | <code>tüläügä</code> | <code>tüläwgä</code> | за­кон­ны кул­лан­ган­да Рос­сия Фе­де­ра­ци­я­се Пен­сия фон­ды­на ими­ни­ят кер­тем­нә­рен тү­лә­ү­гә тиң­лә­нә<br>Same glide in the dative түләүгә. Compare 2314 and 3296. The soft break has no sound. |
| [13,605 · 40](../batch-14/findings.tsv#L242) | sent_014003 | <code>еглап</code> | <code>yıglap</code> | <code>yığlap</code> | дәүләтне дә бетердек, бу көнгә дә калдык!»—дип еглап сөйли дигәч, безгә дә шул көн йе-тмәсен дип<br>Crying as in еглаган at 12020 and еглавы at 10883 requires the back consonant. The g in 6633 and 14129 merits the same review. |
| [13,655 · 30](../batch-14/findings.tsv#L259) | sent_014053 | <code>Ауросоюз</code> | <code>Aurosoyuz</code> | <code>Awrosoyuz</code> | нигезендә яңа милли дәүләтләр барлыкка килә һәм алар Ауросоюз һәм ТАКО (НАТО) кебек планетар структураларга кертелә<br>A clipping of Ауропа followed by союз for the European Union. Preserve the same glide as in 2144 and 7358 and in Аурупа at 13652. |
| [14,129 · 33](../batch-15/findings.tsv#L65) | sent_014531 | <code>егларга</code> | <code>yıglarğa</code> | <code>yığlarğa</code> | елдан, белмим, бер-ике көннән музыкасын тыңларга да, тыңлагач, егларга да кеше калма-ячагын уйлап-уйлап еглый иде<br>Crying upon hearing music uses the same back stem as еглаган in 12020 and еглавы in 10883. Compare 13605. |
| [14,129 · 38](../batch-15/findings.tsv#L67) | sent_014531 | <code>еглый</code> | <code>yıglıy</code> | <code>yığlıy</code> | тыңларга да, тыңлагач, егларга да кеше калма-ячагын уйлап-уйлап еглый иде<br>Same crying verb in the finite form. The switch to ый preserves ğ. |

**Supplemental comparison from an earlier batch**

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context |
|---|---|---|---|---|---|
| [6,633 · 38](../../../data/training.jsonl#L6633) | sent_006951 | `егласыннар` | `yıglasınnar` | `yığlasınnar` | вафатыгыздан соң юксынсыннар вә кайгырып егласыннар · Grieving after a death. Compare еглаган at 12,020. |

<a id="c05"></a>

## C05 · Consonants in stems with nonstandard or interrupted spelling

**8 clear findings, 5 supplemental occurrences and 1 related S37 consonant change applied.** [Verified changes](C05-applied.json). [All 14 positions](C05-comparison.tsv).

Preserve source vowels and word breaks. The [earlier decisions](../review-1-5/judgment.md#L759) give `kuñel` at 1,396, `kup` at 2,463 and `kuptawışlı` at 4,204. At 12,921 preserve the C03 change to `mäğlüm`. At 13,401 only the initial consonant changed, giving `kup`. The [S37 source question](source-review.md#s37) about changing куп to күп remains open. If the source is later corrected, the target would then become `küp`. Count the original finding only once.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [10,120 · 5](../batch-11/findings.tsv#L27) | sent_010485 | <code>куңел</code> | <code>quñel</code> | <code>kuñel</code> | Пинчовиусның „Хәзерге заман сугышында куңел каршылыгының көче" дигән китабы акылның контрольлек итүен ничек<br>The book title concerns the mind. Match куңел нурын in sent_001559. Keep the printed у and restore the front stem consonant k of күңел. |
| [10,395 · 3](../batch-11/findings.tsv#L95) | sent_010764 | <code>куреп</code> | <code>qurep</code> | <code>kurep</code> | Бу хәлне куреп, дона Арминда, —мач килеп торуын әйт әле син<br>The participle means seeing this situation, күреп. Keep printed у but use the front stem k as in курсәтә in sent_001559 and куңел at 10120. |
| [10,500 · 21](../batch-11/findings.tsv#L108) | sent_010871 | <code>тобәкара</code> | <code>tobäqara</code> | <code>tobäkara</code> | табигатьтән файдалану комиссиясе 2003 елның 17 декабренә кадәр, Идел буе тобәкара табигатьне саклау прокуроры вазыйфаларын башкаручы протестындагы тәкъдимнәрне исәпкә<br>Interregional is тобәк + ара despite printed о for ө. Keep k at the end of the first component as in 27 occurrences of төбәкара, including 672 and 1320. |
| [10,748 · 9](../batch-11/findings.tsv#L158) | sent_011121 | <code>кузаллауларны</code> | <code>quzallawlarnı</code> | <code>kuzallawlarnı</code> | Күпбуыннар” бүлеге буенча белемнәрне ныгыту, системалаштыру, тирәнәйтү;<br>2. математик кузаллауларны җәелдерү, иҗади фикерләүне, игътибарны, хәтерне һәм сөйләмне үстерү<br>Mathematical conceptions derive from күз + аллау. Compare күзаллау at 10486. Preserve the printed у but retain stem k as in куңел at 1396. |
| [10,757 · 34](../batch-11/findings.tsv#L169) | sent_011130 | <code>куңелдән</code> | <code>quñeldän</code> | <code>kuñeldän</code> | болай диде:<br>— Без, механизаторлар, партиянең бу карарын чын куңелдән яклыйбыз<br>The phrase means sincerely. Keep the written у but restore the stem k in this ablative as in куңел at 1396. Compare 10120. |
| [10,861 · 41](../batch-11/findings.tsv#L188) | sent_011236 | <code>куз</code> | <code>quz</code> | <code>kuz</code> | почмакларында да, массалар Лениннам башка көрәшүне һәм жинуне куз алларына китерә алмадылар<br>In күз алларына китерә the noun means eye. Preserve printed у but retain stem k, as in 10748 and the full form at 10808. This is not a back-vowel noun. |
| [12,335 · 29](../batch-13/findings.tsv#L118) | sent_012721 | <code>Республи- касы</code> | <code>Respubli- qası</code> | <code>Respubli- kası</code> | статусы югалган мизгелдә тәмамлана, әмма ул Татарстан Республи- касы Президентын сайлауларның гомуми нәтиҗәләре рәсми басы- лып чыккан<br>Read through the printed space and break in Татарстан Республи- касы. The second fragment begins with the borrowed k of Республика, as in 12334. Preserve the separators and the suffix -sı. |
| [12,921 · 32](../batch-13/findings.tsv#L380) | sent_013315 | <code>купкырлы</code> | <code>qupqırlı</code> | <code>kupqırlı</code> | сүз сәнгатендә үзенә бер дәверне тәшкил итүче, гаять купкырлы, иҗади шәхес. Аның бай әдәби мирасы күп дистә<br>A multifaceted creative person. The first element is күп with printed у, as in куптавышлы in the first review and куп at 2463. Keep u, change the first consonant only. Compare күпкырлы at 12784. |

**Related forms.** At 13,401, 18,974, 19,514 and 21,639 куп means many. The other two phrases are чаралар күрелгән and күздә тота in standard spelling. Comparison does not extend coverage.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context |
|---|---|---|---|---|---|
| [13,401 · 7](../../../data/training.jsonl#L13401) | sent_013797 | `куп` | `qup` | `kup` | партиянең күрсәтмәләренә карамастан, куп кенә парторганнарда һәм |
| [18,974 · 6](../../../data/training.jsonl#L18974) | sent_019402 | `куп` | `qup` | `kup` | бер-берсенә каршы исәпсез куп явызлыклар, хыянәтләр һәм |
| [19,514 · 22](../../../data/training.jsonl#L19514) | sent_019946 | `куп` | `qup` | `kup` | тарафыннан ясалган бик куп репрессияләр, „ирек сөюләре |
| [20,415 · 16](../../../data/training.jsonl#L20415) | sent_020848 | `курелгән` | `qurelgän` | `kurelgän` | җитештерүне арттыру өчен курелгән чаралар турында һәм |
| [21,639 · 22](../../../data/training.jsonl#L21639) | sent_022074 | `куп` | `qup` | `kup` | мораль-политик бердәмлеге булдырылды, куп милләтле Советлар Союзының |
| [28,240 · 24](../../../data/training.jsonl#L28240) | sent_028690 | `куздә` | `quzdä` | `kuzdä` | аңа аңлату максатын куздә тота.Укучыны тыңлаучыга |

<a id="c06"></a>

## C06 · Compound boundaries, initial vowels and detached endings

**9 clear findings and 4 supplemental occurrences applied.** [Verified changes](C06-applied.json). [All 13 positions](C06-comparison.tsv). Keep the Cyrillic text as printed.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [10,054 · 1](../batch-11/findings.tsv#L11) | sent_010418 | <code>ерриторияләрне</code> | <code>yerritoriälärne</code> | <code>erritoriälärne</code> | ерриторияләрне һәм биналарны карарга;<br>2. ялган документлар, подлоглар, урлаулар, законнарны<br>The inspection covers premises and territories. The clipped start of территорияләрне leaves stem-internal e, with no initial glide. Preserve the missing т. |
| [10,171 · 1](../batch-11/findings.tsv#L34) | sent_010537 | <code>езмәтләр</code> | <code>yezmätlär</code> | <code>ezmätlär</code> | езмәтләр җыелмасы һәм чик индекс күрсәткеченә туры килүче уңайлыклар<br>The list of heating and water services starts with clipped хезмәтләр. Read the surviving internal е without a glide. Compare row 10054. Leave the missing х absent. |
| [11,045 · 8](../batch-12/findings.tsv#L14) | sent_011421 | <code>бензоцистернасын</code> | <code>benzotsisternasın</code> | <code>benzosisternasın</code> | Кичә безнең очучылар немецларның 11 танкысын, 42 автомашинасын, берничә бензоцистернасын, 3 кичүен юк иттеләр һәм сафтан чыгардылар, сугыш припаслары<br>цистерна begins the second component, as in the reviewed автоцистерна family. Use initial s at the boundary, keeping -sın. |
| [11,989 · 16](../batch-12/findings.tsv#L367) | sent_012375 | <code>Октябрының</code> | <code>Oqtyabrınıñ</code> | <code>Oktyabrınıñ</code> | революциясенең 40 еллыгын бәйрәм итүгә хәзерләнү турында»-гы карарында Октябрының 40 еллыгын үткәрүгә хәзерлекне халыкара әһәмияте булган бөтенхалык бәйрәменә<br>Both occurrences refer to the same anniversary. Keep k as in Бөек Октябрь earlier in the sentence. No calendar reading and no ь in this inflected source. Keep -ınıñ. |
| [12,979 · 27](../batch-13/findings.tsv#L406) | sent_013373 | <code>ящигы</code> | <code>yäşçigı</code> | <code>yaşçigı</code> | сайлау бюллетеньнәрен кабул итү өчен кечерәйтелгән күләмдәге сайлау ящигы биреп, комиссия членын яки шул эшкә махсус билгеләнгән<br>Same ballot box as ящикларын and ящикларны in 12509. The card explicitly preserves ya across inflection. Keep the written voicing г and suffix ы. Compare the same unexplained front vowel in the suggestion box at 20848. The Academy case PILLAR-BOX gives yäşçiğı (tests/antat_gold_reference_cases.py, line 4746), but the card sets the dataset stem. |
| [13,231 · 23](../batch-14/findings.tsv#L78) | sent_013627 | <code>печьләренә</code> | <code>peçʼlärenä</code> | <code>peçlärenä</code> | кереп, социалистик ярыш договоры төзегәннәр һәм эшчеләргә мартен печьләренә ремонт ясау планын үтәү буенча үзләре белән ярышырга<br>The furnace noun ends in ч. The sign marks gender and adds no softness, as with речьләрендә at 13257. Compare печь at 5704 and batches 6–10 clear decisions under §§12, 35. |
| [13,278 · 40](../batch-14/findings.tsv#L106) | sent_013674 | <code>ерунда</code> | <code>yırunda</code> | <code>yerunda</code> | итеп, „эзлекле демократиянең" абсолюте итеп карыйлар (һәм мондый ерунда тагын ничек атала тор-гандыр<br>Russian noun for nonsense requires initial ye under §33. The back reading of ел does not apply. |
| [13,992 · 1](../batch-14/findings.tsv#L424) | sent_014393 | <code>Я</code> | <code>YÄ</code> | <code>Yä</code> | Я бездә бик күп булгалаган үзгәртеп төзүләрнең берсе белән<br>The opening conjunction pairs with яисә. Use sentence case for this ordinary word. Compare 15050 and lowercase я at 170. The letter label at 10384 has a different function. |
| [14,575 · 5](../batch-15/findings.tsv#L260) | sent_014978 | <code>енең</code> | <code>yeneñ</code> | <code>eneñ</code> | Р. Фәйзуллин «Сайланма әсәрләр»енең биштомлыгы чыгу уңаеннан язылган «Ташларны барлар вакыт» мәкаләсендә<br>After the title ending in әсәрләр the possessive begins with e, no initial glide after r. Exact parallel «Әсәрләр»енең in 2123. See review-1-5/clear.md for sent_002338. |

**Additional occurrences for review**

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context |
|---|---|---|---|---|---|
| [15,050 · 1](../../../data/training.jsonl#L15050) | sent_015454 | `Я` | `YÄ` | `Yä` | Я билне кыса төшеп |
| [17,677 · 1](../../../data/training.jsonl#L17677) | sent_018097 | `Я` | `YÄ` | `Yä` | Я Раббым, барлык мөселманнарга |
| [20,848 · 25](../../../data/training.jsonl#L20848) | sent_021282 | `Ящигы` | `Yäşçigı` | `Yaşçigı` | бүлеге башлыгын “Ышаныч Ящигы” эшен коррупция күренешләре |
| [22,286 · 1](../../../data/training.jsonl#L22286) | sent_022725 | `Я` | `YÄ` | `Yä` | Я бөтен власть буржуазиягә |

At 15,050 the conjunction pairs with яки. At 22,286 it introduces a political alternative. At 17,677 the speaker addresses God. [Intertat](https://intertat.tatar/news/paigambarebeznen-in-yaratkan-dogasy-5876580) uses Йә Раббым in a prayer, supporting the front vowel. Compare йә рабби in row 49. In all four sentence openings, §33 and [ordinary capitalization](../../../DATASET_CARD.md#L93) give `Yä`. Keep the Russian pronoun `Ya` at 136, 5,501 and 8,271. Both letter labels at 10,384 remain in J13.

In the name Ышаныч Ящигы at 20,848, the box collects reports. The [ящик stem rule](../../../DATASET_CARD.md#L191) applies just as it does to the ballot box. Retain the capital Y. These comparisons do not extend coverage.

<a id="c07"></a>

## C07 · Russian nouns in -ие and their inflections

**12 clear findings and 1 supplemental occurrence applied.** [Verified changes](C07-applied.json). [All 13 positions](C07-comparison.tsv).

The [dataset decision on §33](../../../DATASET_CARD.md#L173) gives `-iye` or `-iyem` in a [clearly Russian phrase](../../../DATASET_CARD.md#russian-wording-inside-tatar-prose). The [Russian forecast, page 3](https://pravo.tatarstan.ru/file/npa/2024-11/1514987/npa_1514988.pdf#page=3) identifies Развитие АПК as a program title in the same paragraph as the development of personal subsidiary farms. In 12,350 and 14,996 the Tatar noun follows the closing quotation mark.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [10,184 · 28](../batch-11/findings.tsv#L38) | sent_010550 | <code>содержание</code> | <code>soderjanie</code> | <code>soderjaniye</code> | көченә кергән көнгә билгеләнгән акчалата тулы керемнән (денежное содержание) чыгып, пенсиягә өстәмә түләү билгеләү көненә Татарстан Республикасы<br>The bracketed Russian equivalent of the payment has an agreeing neuter adjective already rendered denejnoye. Complete the same Russian gloss with -iye. |
| [10,299 · 18](../batch-11/findings.tsv#L62) | sent_010667 | <code>развитие</code> | <code>razvitie</code> | <code>razvitiye</code> | строения человеческих языков и его влиянии на духовное развитие человеческого рода” дип исемләнгән хезмәтендә, иң беренче булып<br>Humboldt’s full Russian title has the agreeing phrase духовное развитие. Match the Russian contexts in 1801, 4378 and 4804. The industrial park label at 6022 is a standalone name. |
| [11,003 · 8](../batch-12/findings.tsv#L7) | sent_011379 | <code>управление</code> | <code>upravlenie</code> | <code>upravleniye</code> | Берләшкән дәүләт сәяси идарәсе (Объединенное государственное политическое управление (ОГПУ)) архив документларына һәм мәгълүматларына таянып та шуны<br>Full Russian expansion of ОГПУ inside parentheses, with three agreeing Russian adjectives. Compare управление at 4921. The first adjective already reflects ё. |
| [12,106 · 34](../batch-13/findings.tsv#L34) | sent_012492 | <code>изъятием</code> | <code>izyatiem</code> | <code>izyatiyem</code> | мөрәҗәгать итүчегә (вәкаләтле вәкиле) шәхсән астында роспись белән изъятием у мөрәҗәгать итүченең (вәкаләтле вәкиле) оригинала документ, анда<br>Russian instrumental followed by у, surrounded by other Russian case forms in a mixed passage. Compare the card’s описанием → opisaniyem. Keep the separating glide in изъя-. |
| [12,350 · 23](../batch-13/findings.tsv#L121) | sent_012736 | <code>Развитие</code> | <code>Razvitie</code> | <code>Razvitiye</code> | хуҗалыкларның булган потенциалын һәм үсеш тенденцияләрен, шулай ук «Развитие АПК» программасын гамәлгә ашыру буенча билгеләнгән чараларны исәпкә<br>The Russian parallel explicitly pairs this program with the other development program translated here. Use -iye within the quoted Russian name. Compare 14996, and distinguish the standalone industrial park name at 6022. |
| [12,561 · 37](../batch-13/findings.tsv#L222) | sent_012949 | <code>Причастие</code> | <code>Priçastie</code> | <code>Priçastiye</code> | элекке заманда хәрбиләрне "төрт"үче - "трутень" дип атаганнар;<br>\- «Причастие» - кушылып уртак хәрәкәт итүне аңлата<br>The introduction explicitly identifies Russian words, with a Tatar explanation after each headword or a Tatar to Russian pairing. The Russian headword has -iye, unlike телевидение in Tatar running text at 12569. |
| [13,110 · 23](../batch-14/findings.tsv#L47) | sent_013505 | <code>высказывание</code> | <code>vıskazıvanie</code> | <code>vıskazıvaniye</code> | эчендә генә вазыйфасын тулысынча үти ала торган хәбәрләмәләрдән (высказывание) оешканы күренә, чөнки бер үк җөмләне төрле контекст<br>This is the Russian linguistic equivalent of хәбәрләмәләр, set off as an untranslated gloss. Use Russian -iye. |
| [13,479 · 6](../batch-14/findings.tsv#L173) | sent_013875 | <code>кронирование</code> | <code>kronirovanie</code> | <code>kronirovaniye</code> | Бирү турында гариза рөхсәт вырубку, кронирование яки агачлар утырту һәм агач-куаклар (Кушымта 1 Административ регламент<br>The Russian list вырубку, кронирование is embedded in the permit text. The accusative вырубку establishes the language before the Tatar switch at яки. |
| [14,086 · 39](../batch-15/findings.tsv#L39) | sent_014488 | <code>наслоение</code> | <code>nasloyenie</code> | <code>nasloyeniye</code> | да үстереп, Фейербах материализмының идеалистик һәм дини-этик катламнарын (наслоение) алып ташладылар<br>A separate Russian gloss for катламнарын calls for -iye as with высказывание at 13110. Retain the first glide too. |
| [14,279 · 4](../batch-15/findings.tsv#L123) | sent_014681 | <code>уведомление</code> | <code>uvedomlenie</code> | <code>uvedomleniye</code> | Палата Белгече:<br>— регистрирует уведомление яки хат баш тарту турында;<br>— мөрәҗәгать итүчегә (аның<br>Direct object in the Russian phrase регистрирует уведомление. The switch to Tatar begins at яки. Contrast 14259. |
| [14,621 · 8](../batch-15/findings.tsv#L286) | sent_015024 | <code>красноречие</code> | <code>krasnoreçie</code> | <code>krasnoreçiye</code> | Пәйгамбәребез (сгв) заманында гарәп теленең сүз сәнгате (красноречие) иң югары баскычта булган, һәм ул вакытта яшәгән<br>Explicit Russian equivalent in parentheses after сүз сәнгате. Contrast integrated activity nouns in 14502. |
| [14,996 · 23](../batch-15/findings.tsv#L522) | sent_015400 | <code>Развитие</code> | <code>Razvitie</code> | <code>Razvitiye</code> | хуҗалыкларның булган потенциалын һәм үсеш тенденцияләрен, шулай ук «Развитие АПК» программасын гамәлгә ашыру буенча билгеләнгән чараларны исәпкә<br>Russian program title corroborated by the parallel text. The Tatar construction begins outside the quote. Compare 12350, unlike the single industrial park label in 6022. The different ЖЧЖ and ҖЧҖ at 12350 and here follow the source. |

**Additional occurrence for review**

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context |
|---|---|---|---|---|---|
| [28,721 · 13](../../../data/training.jsonl#L28721) | sent_029175 | `кронирование` | `kronirovanie` | `kronirovaniye` | бирү буенча вырубку, кронирование яки утыртуны, агач |

The same Russian list вырубку, кронирование ends before яки in 13,479 and 28,721. Comparing 28,721 does not extend coverage.

**Context checks.** Row 4,646 already gives `nasloyeniye` for the same parenthetical gloss as 14,086. In 12,106 the instrumental изъятием continues into the Russian preposition у. The [earlier decision at 2,901](../review-1-5/judgment.md#L464) keeps the isolated уведомлением between Tatar phrases compact. Likewise retain compact `ie` for the park name in 6,022, управление һәм бүлекләрендә in 12,955 and 21,998, and уведомление белән in 10,567. The Russian verb регистрирует in 14,279 governs уведомление directly.

<a id="c08"></a>

## C08 · Russian plural adjectives and participles

**7 clear findings and 8 supplemental occurrences applied.** [Verified changes](C08-applied.json). [All 15 positions](C08-comparison.tsv).

Use the [dataset decision on Russian plural endings](../../../DATASET_CARD.md#L1000) under §33. Each proposal inserts one `y` in the final `-ie`. Preserve the source and all other characters.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [10,916 · 27](../batch-11/findings.tsv#L192) | sent_011292 | <code>представляющие</code> | <code>predstavlyayuşçie</code> | <code>predstavlyayuşçiye</code> | махсус технологияләр буенча башкарыла торган газоннар - газоннар;<br>— катнаш представляющие ярашуы катлам күрсәтелгән югарырак (мәсәлән, плитка, утопленная бу<br>This is an unadapted Russian plural participle among mixed-language fragments, with no Tatar possessive or noun ending. Compare проживавшие in the card. The clipped ы at the opening has its own output. |
| [12,308 · 32](../batch-13/findings.tsv#L116) | sent_012694 | <code>Челнинские</code> | <code>Çelninskie</code> | <code>Çelninskiye</code> | раслау хакында» 26/12 номерлы Карарын көчен югалткан дип танырга, «Челнинские известия» газетасының 2013 елның 25 сентябрендәге 72 санында бастырылган<br>Russian plural adjective in a newspaper title, agreeing with известия already rendered izvestiya. Compare Военные известия at 2015. The same compact adjective also occurs at 26608. |
| [12,853 · 15](../batch-13/findings.tsv#L355) | sent_013245 | <code>представившие</code> | <code>predstavivşie</code> | <code>predstavivşiye</code> | пунктта" 2.6.1 административ регламентын органнары һәм оешмалары, тапшырмаган (несвоевременно представившие) запрошенные һәм карамагында карамагында документ яки мәгълүматлар, тиеш<br>несвоевременно представившие is an entirely Russian parenthesis. The plural -ие gives -iye as in проживавшие. Adjacent запрошенные already has Russian -ıye. |
| [13,151 · 15](../batch-14/findings.tsv#L58) | sent_013547 | <code>достигшие</code> | <code>dostigşie</code> | <code>dostigşiye</code> | гражданнар даими яисә күбесенчә яшәүче җирлек территориясендә һәм достигшие бу вакытта уздыру гавами тыңлаулар 18 яше, шулай ук<br>Russian plural participle describing citizens who reached 18. The mixed syntax leaves the inflection recognizably Russian. |
| [13,327 · 14](../batch-14/findings.tsv#L122) | sent_013723 | <code>Казанские</code> | <code>Kazanskie</code> | <code>Kazanskiye</code> | елда «рәссам-декоратор» белгечлеге буенча Казан сәнгать училищесын тәмамлый, «Казанские ведомости» газетасы, «Идел», «Салават купере» журналлары кебек Казан<br>Russian plural adjective in a newspaper title, like the adjective in Русские ведомосте at 3067. The earlier source ends in е. |
| [13,506 · 28](../batch-14/findings.tsv#L182) | sent_013902 | <code>Сельские</code> | <code>Selʼskie</code> | <code>Selʼskiye</code> | һәм (яисә) хезмәт катнашуы турында мәгълүмат «Авыл Утлары», «Сельские Огни» район газетасында басылып чыгарга (халыкка җиткерергә) һәм<br>Russian plural adjective agreeing with Огни in the paper’s parallel Russian title. Compare 13327. Recheck 25786 at review. |
| [14,531 · 9](../batch-15/findings.tsv#L239) | sent_014934 | <code>Обновленческие</code> | <code>Obnovlençeskie</code> | <code>Obnovlençeskiye</code> | Әлеге һәм башка сорауларга күптән түгел Казанда узган "Обновленческие движения в исламе" дип исемләнгән халыкара фәнни-гамәли конференциянең<br>Russian plural adjective within the full quoted conference title. Match the Russian reading already used in dvijeniya. |

**Additional occurrences for review**

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context |
|---|---|---|---|---|---|
| [16,496 · 17](../../../data/training.jsonl#L16496) | sent_016909 | `Русские` | `Russkie` | `Russkiye` | эчтәлекле мәкаләне урнаштырган «Русские Ведомости» редакциясе дә |
| [17,909 · 3](../../../data/training.jsonl#L17909) | sent_018331 | `Большие` | `Bolʼşie` | `Bolʼşiye` | ПОСТАНОВЛЕНИЕ с.Большие Ключи КАРАР «17» октябре |
| [19,204 · 11](../../../data/training.jsonl#L19204) | sent_019633 | `Менделеевские` | `Mendeleyevskie` | `Mendeleyevskiye` | үткәрү турындагы хәбәрне «Менделеевские новости» һәм «Менделеевск |
| [20,118 · 22](../../../data/training.jsonl#L20118) | sent_020551 | `обладающие` | `obladayuşçie` | `obladayuşçiye` | үзидарә органнарына җирлеге, обладающие хокукларыннчы закон чыгару |
| [20,516 · 5](../../../data/training.jsonl#L20516) | sent_020949 | `Агрызские` | `Agrızskie` | `Agrızskiye` | карарны «Әгерҗе хәбәрләре» («Агрызские вести») район газетасында |
| [25,542 · 15](../../../data/training.jsonl#L25542) | sent_025989 | `Камские` | `Kamskie` | `Kamskiye` | Менделеевск муниципаль районындагы «Камские зори» балалар һәм |
| [25,786 · 10](../../../data/training.jsonl#L25786) | sent_026233 | `Сельские` | `Selʼskie` | `Selʼskiye` | хисап «Авыл Утлары», «Сельские Огни» район газетасында |
| [26,608 · 32](../../../data/training.jsonl#L26608) | sent_027056 | `Челнинские` | `Çelninskie` | `Çelninskiye` | елның 13 августындагы 3935 номерлы, «Челнинские известия» газетасында басылып |

The two repeated newspaper names at 25,786 and 26,608 match 13,506 and 12,308. At 16,496, 19,204 and 20,516 the adjectives agree with the plural nouns in the Russian newspaper titles. At 25,542 the shelter’s quoted name Камские зори follows the [Березовские зори precedent](../../../DATASET_CARD.md#L154). At 17,909 the Russian address ПОСТАНОВЛЕНИЕ с.Большие Ключи ends before КАРАР. Compare the [address rule](../../../DATASET_CARD.md#L1001) and the integrated Tatar place name in 3,117.

At 20,118 обладающие is a Russian participle referring to authorities with a legislative right, like учитывающие at 7,241. The corresponding participles in 10,916 and 13,151 also describe plural subjects in mixed administrative prose. In contrast, командующие in 27 names a single commander, and татарның Островские at 21,251 refers to one writer. Keep compact `ie` in those possessives.

**For the later scan.** [22,594](../../../data/training.jsonl#L22594), sent_023034, prints слебующие өстәмәләр, currently `slebuyuşçie`. Check the apparent typo for следующие before deciding whether to preserve б or repair the source. Excluded from these 15. Comparisons do not extend coverage.

<a id="c09"></a>

## C09 · Russian -ия and ц in citations

**10 clear findings and 3 supplemental occurrences applied across 12 sentences.** [Verified changes](C09-applied.json). [All 13 positions](C09-comparison.tsv).

Use the [Russian wording decision](../../../DATASET_CARD.md#russian-wording-inside-tatar-prose) and [the card’s treatment of -ия](../../../DATASET_CARD.md#L184) under §33 in the twelve Russian endings. For 12,652 apply the [Russian inflection precedent](../../../DATASET_CARD.md#L267) for initial ц. The adjective keeps its Russian genitive plural ending even though the next noun has Tatar suffixes. The proposed `ts` depends on that reading. Section 37 alone would give initial `s` in an adapted loan.

At 12,633 change only the two endings in the Latin text. Preserve both joins, all source text and the baseline punctuation. The independent questions in S12, S15 and S38 remain open. For later verification, apply the substitution at baseline target offset 58 before the one at 27.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [10,335 · 16](../batch-11/findings.tsv#L76) | sent_010703 | <code>хрестоматия</code> | <code>xrestomatiä</code> | <code>xrestomatiya</code> | башлап 1838 елда Казан университеты студенты Мартиньян-Иванов тарафыннан «Татарская хрестоматия» дигән китабында беркадәр үрнәкләр җыелып, 1842 елда бастырып чыгарыла<br>The full book title is Russian, with Татарская agreeing with хрестоматия. Use -iya as in the Russian title with фонохрестоматия at sent_005061. |
| [10,638 · 19](../batch-11/findings.tsv#L138) | sent_011011 | <code>территория</code> | <code>territoriä</code> | <code>territoriya</code> | өлеш керткән галим Әмир Нәҗип түбәндәгеләрне билгеләп уза: «...территория Джучеева улуса была довольно обширной, и Золотая Орда<br>The noun opens a direct Russian quotation with Джучеева улуса была. Compare Tatar территорияне at 10524. The whole quoted clause has Russian grammar. |
| [10,752 · 34](../batch-11/findings.tsv#L161) | sent_011125 | <code>Россия</code> | <code>Rossiä</code> | <code>Rossiya</code> | Современник», «Аврора», «Волга», «Байкал» кебек журналларда һәм «Литературная Россия», «Комсомольская правда» кебек үзәк газеталарда да урын ала<br>Литературная Россия is a Russian newspaper title with adjective agreement. Contrast Россия in the Tatar exhibition title at 10647. |
| [11,041 · 10](../batch-12/findings.tsv#L13) | sent_011417 | <code>РОССИЯ</code> | <code>ROSSİÄ</code> | <code>ROSSİYA</code> | Республикасының социаль-икътисадый үсешенә зур өлеш керткән өчен «ЕДИНАЯ РОССИЯ» Бөтенроссия сәяси партиясе Татарстан региональ бүлеге Региональ башкарма<br>The party name is quoted in Russian with the agreeing adjective ЕДИНАЯ. Compare Литературная Россия at 10752 and the same party at 22387. The separate given name Валерия is integrated into Tatar prose. |
| [11,483 · 11](../batch-12/findings.tsv#L149) | sent_011864 | <code>происхождения</code> | <code>proisxojdeniä</code> | <code>proisxojdeniya</code> | кустарниковая һәм травянистая яндыру тыела естественного һәм ясалма происхождения (шул исәптән парклар, скверлар, бакчалар, яшеллек арта бара<br>Russian genitive governed by естественного despite intervening һәм ясалма. The parallel landscaping phrase естественного происхождения at row 5049 uses proisxojdeniya. No Tatar suffix. |
| [12,606 · 38](../batch-13/findings.tsv#L250) | sent_012994 | <code>Армия</code> | <code>Armiä</code> | <code>Armiya</code> | Поиск» («Эзләнү») исемле китабын 50 мең тираж белән «Советская Армия» нәшриятында бастырып чыгара һәм уңай бәя ала<br>The full Russian publisher name Советская Армия has explicit adjective agreement. The Tatar noun нәшриятында follows outside the title. Compare the integrated Tatar Армия өчен in 12584. |
| [12,633 · 3](../batch-13/findings.tsv#L258) | sent_013021 | <code>Сетеваякомпания</code> | <code>Setevayakompaniä</code> | <code>Setevayakompaniya</code> | Предприятие чаралары<br>2.16<br>"Сетеваякомпания" ААЖ филиалы “Сетеваякомпания" да гы охранутруд чыгымнары: руданы<br>The full Russian name of the company is explicit even across the lost space. Compare 12504 and 9161. Restore -iya regardless of whether spacing is edited. If repairing both fields use Сетевая компания and Setevaya kompaniya. |
| [12,633 · 6](../batch-13/findings.tsv#L263) | sent_013021 | <code>Сетеваякомпания</code> | <code>Setevayakompaniä</code> | <code>Setevayakompaniya</code> | Предприятие чаралары<br>2.16<br>"Сетеваякомпания" ААЖ филиалы “Сетеваякомпания" да гы охранутруд чыгымнары: руданы саклау буенча укыту<br>Second occurrence of the company name. The Tatar locative modifier is outside the quotation. As at 12504, use -iya. If repairing both fields use Сетевая компания and Setevaya kompaniya. |
| [12,652 · 23](../batch-13/findings.tsv#L281) | sent_013040 | <code>ценностных</code> | <code>sennostnıx</code> | <code>tsennostnıx</code> | социаль эффекте һәм проявляются арттыру интеллектуаль потенциалын, үзгәртү ценностных ориентирларны һәм нормаларын үз-үзеңне тоту индивидуумов, - дип, ахыр<br>Russian inflection -ных is intact in a passage with several untranslated Russian fragments, including проявляются and индивидуумов. Use the Russian initial ts, unlike adapted Tatar цена. |
| [14,703 · 10](../batch-15/findings.tsv#L352) | sent_015106 | <code>революция</code> | <code>revolyutsiä</code> | <code>revolyutsiya</code> | йөз башындагы революция-түнтәрешләр, аны бөтендөньяга җәелдерергә омтылышлар (мировая революция), хосуси милекне бетерү, берничә буынны гарипләндергән сугыш, җирне<br>Russian parenthetical мировая революция. Contrast the first occurrence inside the Tatar compound, correctly compact. |

**Additional occurrences for review**

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context |
|---|---|---|---|---|---|
| [22,387 · 10](../../../data/training.jsonl#L22387) | sent_022827 | `РОССИЯ` | `ROSSİÄ` | `ROSSİYA` | керткән өчен «ЕДИНАЯ РОССИЯ» Бөтенроссия сәяси партиясенең |
| [23,629 · 12](../../../data/training.jsonl#L23629) | sent_024070 | `хрестоматия` | `xrestomatiä` | `xrestomatiya` | М. Иванов, «Татарская хрестоматия» хезмәтенең керешендә «Оренбург |
| [24,585 · 27](../../../data/training.jsonl#L24585) | sent_025031 | `Россия` | `Rossiä` | `Rossiya` | тануны» яклап («Революционная Россия» 2 № 18, «Милли коллык һәм |

The party name at 22,387 repeats 11,041 and the book title at 23,629 repeats 10,335. At 24,585 the quoted title and issue number identify a Russian publication, as at 10,752. Keep `Rossiä` in Бердәм Россия at 924, `ROSSİÄ` in РОССИЯ ӨЧЕН at 15,674, and the compact ending of хрестоматиясенең later in 23,629. At 14,703 the first революция is part of a Tatar compound, while the parenthesis gives its Russian equivalent. Comparison rows do not extend coverage.

<a id="c10"></a>

## C10 · Personal names, places and regional names

**11 clear findings and 1 supplemental occurrence applied across 11 sentences.** [Verified changes](C10-applied.json). [All 12 positions](C10-comparison.tsv).

Use §§15–16 for G and Ğ, §§19–20 for K and Q, and §33 for the glide. Preserve printed vowels, inflections and separators. The evidence below identifies the names or supports the readings. The Latin forms follow the dataset conventions.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [10,514 · 5](../batch-11/findings.tsv#L114) | sent_010885 | <code>Шакарим</code> | <code>Şaqarim</code> | <code>Şakarim</code> | Оештыручылар: «Социосфера» фән-нәшрият үзәге, Шакарим исемендәге Семипалатинск (Семей) дәүләт университеты, Семипалатинск рус социаль-мәдәни<br>Semey identifies the university named after Шәкәрім. The university confirms Kazakh к, not қ. Retain the printed Tatar vowels and use k. |
| [11,001 · 3](../batch-12/findings.tsv#L2) | sent_011377 | <code>Кульма</code> | <code>Qulʼma</code> | <code>Kulʼma</code> | Алар арасында Кульма янындагы бәрелештә үзен күрсәткән өчен генералмайор дәрәҗәсенә күтәрелгән<br>The location is Kulm in Bohemia. Its borrowed initial is k. Preserve the printed ending and soft l. |
| [11,038 · 33](../batch-12/findings.tsv#L11) | sent_011414 | <code>Ярилова</code> | <code>Yärilova</code> | <code>Yarilova</code> | министры урынбасары, федераль оештыру комитетының җаваплы сәркатибе Ольга Ярилова, дәүләт һәм муниципаль хакимият органнары җитәкчеләре, мөфтиләр, дин<br>The deputy minister is Ольга Ярилова. The Russian surname requires initial Ya, without Tatar fronting from the following и. |
| [11,071 · 19](../batch-12/findings.tsv#L22) | sent_011447 | <code>Гайнетдиновадан</code> | <code>Gaynetdinovadan</code> | <code>Ğaynetdinovadan</code> | елда Курган өлкәсендә Ф. Йосыпов Сабира Шәфикъ кызы Гайнетдиновадан (1907 елгы), 1978 елда Р. Ягъфәров Сабира Гайнетдиновадан (1907) әлеге дастанның<br>The narrator Сабира Шәфикъ кызы has the same Tatar surname base as Ğaynetdinova at 102 and 5031 and Ğaynetdinovalardan at 6614. Ablative -dan does not change initial Ğ. |
| [11,071 · 25](../batch-12/findings.tsv#L23) | sent_011447 | <code>Гайнетдиновадан</code> | <code>Gaynetdinovadan</code> | <code>Ğaynetdinovadan</code> | Шәфикъ кызы Гайнетдиновадан (1907 елгы), 1978 елда Р. Ягъфәров Сабира Гайнетдиновадан (1907) әлеге дастанның фабула характерындагы берәр вариантын язып алганнар<br>The second collection cites the same Сабира, born in 1907. Match word 19 and Ğaynetdinova at 6387. |
| [11,551 · 24](../batch-12/findings.tsv#L183) | sent_011933 | <code>Свияга</code> | <code>Sviäga</code> | <code>Sviyaga</code> | Кабинетының 2005 елның 29 декабрендәге 644 номерлы карары белән гамәлгә куелган «Свияга елгасы» төбәк әһәмиятендәге табигый ядкәр чикләре (ЕГРНда зона<br>Tatarica identifies the river and related Свияжск. The Russian stem has internal iya, as in the card's Свияжски and row 8201, not a compact ending. |
| [11,712 · 1](../batch-12/findings.tsv#L234) | sent_012097 | <code>Кайс</code> | <code>Kays</code> | <code>Qays</code> | Кайс ибн Әбү Гарзадан риваять ителә ки, Пәйгамбәребез Мөхәммәд<br>The corresponding narration to merchants identifies Qais ibn Abi Gharazah with initial ق. Back-vowel Tatar Кайс supports q, preserving ay and final s. |
| [12,033 · 27](../batch-13/findings.tsv#L18) | sent_012419 | <code>Гәбделбарне</code> | <code>Gäbdelbarne</code> | <code>Ğäbdelbarne</code> | берәүне - Нурлыгаян батырны зур мәхәббәт белән искә алалар:<br>— Гәбделбарне күргән саен аның кебек икенче бер шәп көрәшче-Нурлыгаян<br>Same wrestler as Габделбар earlier. Keep written ә and -ne while retaining the ğ of the name element, as in reviewed Гәбделфәт in 619. |
| [12,864 · 24](../batch-13/findings.tsv#L359) | sent_013256 | <code>Таулы-Карабах</code> | <code>Tawlı-Karabax</code> | <code>Tawlı-Qarabax</code> | СССР территориясендәге Абхазия Республикасы, Молдавия Днестр буе Республикасы, Таулы-Карабах Әрмән Республикасы, Кипрның төньяк өлешендәге Төньяк Кипр Төрек<br>Tatar Latin usage for this particular region has Tawlı Qarabax with initial Q in the second component. Apply the back consonant to Кара and preserve the source hyphen. |
| [13,622 · 38](../batch-14/findings.tsv#L249) | sent_014020 | <code>Янина</code> | <code>Yänina</code> | <code>Yanina</code> | Бартольд, А. Я Якубовский, тарихчы нумизматиклар С. А. Янина, В. В. Кропоткиннар раслыйлар<br>The initials and field identify the same numismatist as both instances in 3215. Use Russian initial Я as Ya. |
| [14,963 · 10](../batch-15/findings.tsv#L476) | sent_015367 | <code>Ершов</code> | <code>Yırşov</code> | <code>Yerşov</code> | ук билгеле булганча, Көньяк-Көнчыгыш авыл хуҗалыгы фәнни-тикшеренү институты, Ершов тәҗрибә кыры мәгълүматларына нигезләнеп, сабан бодаен пар җиренә<br>The field is Ершовское опытное поле. Russian initial Е gives Ye as in the surname at 3793. The same initial in row 20169 is included below for review. |

**Additional occurrence for review**

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context |
|---|---|---|---|---|---|
| [20,169 · 20](../../../data/training.jsonl#L20169) | sent_020602 | `Ершов` | `Yırşov` | `Yerşov` | Казан шәһәре, Николай Ершов урамы, 31а йорт |

**Evidence and comparisons**

- The [university in Semey](https://shakarim.university/kk/news/shakarim-university-zhanga-ataudyng-resmi-martebesi-zhahandyq-damu-zholyndaghy-strategiyalyq-qadam) gives Шәкәрім with к at 10,514. Keep the two printed а vowels. The [encyclopedia entry for Kulm](https://niv.ru/doc/encyclopedia/bse/fc/slovar-202-200.htm) identifies the site in 11,001. Retain the source ending and soft л under §35.
- The [deputy minister’s biography](https://www.kommersant.ru/doc/5941437) and [Tatarstan Academy study, p. 11](https://www.antat.ru/ru/activity/dissertatsionnyy-sovet/dokumenty-kandidatskaya/bugar4ev/%D0%91%D1%83%D0%B3%D0%B0%D1%80%D1%87%D0%B5%D0%B2%20%D0%90%D0%B2%D1%82%D0%BE%D1%80%D0%B5%D1%84_%D0%A0%D0%A0%20%281%29.pdf#page=11) identify Ярилова and Янина. Compare both [mentions of Янина at 3,215](../review-1-5/clear.md#L242).
- At 11,071 both references are to Сабира, born in 1907. The other 31 occurrences of Гайнетдинов and its derivatives have Ğ. At 12,033 the same wrestler appears as Габделбар. Compare [Гәбделфәт at 619](../review-1-5/judgment.md#L216) for initial Ğ with written ә.
- [Tatarica](https://tatarica.org/ru/razdely/priroda/gidrograficheskaya-set/reki/sviyaga) identifies the river at 11,551. Use the [internal iya rule](../../../DATASET_CARD.md#L187) as in Свияжски. At 12,864 [Azatlıq](https://www.azatliq.org/a/torkia_mit/1564261.html) uses Tawlı Qarabax. Preserve the source hyphen.
- [Tirmidhi 1208](https://sunnah.com/tirmidhi/14/5) matches the wording addressed to merchants at 11,712. [Ibn Majah 2145](https://sunnah.com/ibnmajah:2145) gives the same narrator with Arabic ق. Compare Габдел-Кайс at 4,752. Keep both earlier corrections to ğäläyhissäläm.
- The [Saratov university reference, p. 129](https://old.sgu.ru/sites/default/files/textdocsfiles/2024/02/05/arhipova_boldyrev_vysshie_sporovye.pdf#page=129) places the research station at Ершов. The [transport ministry address](https://mindortrans.tatarstan.ru/predpriyatiya/mup_Kazan.htm) confirms Ершова, 31а. The place and street have different referents but share initial Ye, like Андрей Ершов at 3,793. Comparison does not extend coverage.

<a id="c11"></a>

## C11 · Established ё readings in names and loans

**7 clear findings and 6 supplemental occurrences applied across 12 sentences.** [Verified changes](C11-applied.json). [All 13 positions](C11-comparison.tsv).

Under §33 and the [dataset decision on ё](../../../DATASET_CARD.md#L136), a supported ё reading gives `yo` here except after ч in Лигачев, where the card extends §36 to give `o`. Preserve the source text and existing suffixes. The [name policy](../../../DATASET_CARD.md#L146) requires evidence for each person.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [10,045 · 23](../batch-11/findings.tsv#L10) | sent_010409 | <code>Рожнева</code> | <code>Rojneva</code> | <code>Rojnyova</code> | өлкәсенең Купавино юка сукно фабрикасы әрләүчесе М. И. Рожнева, Донбассның данлыклы горнягы Социалистик Хезмәт Герое Н. Мамай<br>The initials, occupation and Kupavino fine cloth mill match Мария Ивановна Рожнёва. Read ё after н. |
| [10,707 · 13](../batch-11/findings.tsv#L150) | sent_011080 | <code>Венев</code> | <code>Venev</code> | <code>Venyov</code> | Сельхозтехника"ның Кукмара район бүлекчәсе механизаторлары, Тула өлкәсенең Венев районы механизаторларының патриотик башлангычына ияреп, тирес-компостлар, торф һәм<br>The Tula district identifies Венёв. The encyclopedia supplies the dotted vowel for both the town and district. Apply yo after н. |
| [11,531 · 8](../batch-12/findings.tsv#L177) | sent_011912 | <code>микрозаемнар</code> | <code>mikrozayemnar</code> | <code>mikrozayomnar</code> | статьяның 1 өлешендә “кече һәм урта эшкуарлык субъектларына микрозаемнар бирүче" сүзләрен “кече һәм урта эшкуарлык субъектларына һәм<br>First quotation. The loan noun заем retains zayom after микро and before Tatar plural -nar, compare заемнар at 3434 and 4935. |
| [11,531 · 29](../batch-12/findings.tsv#L178) | sent_011912 | <code>микрозаемнар</code> | <code>mikrozayemnar</code> | <code>mikrozayomnar</code> | эшкуарлык субъектларына ярдәм итү инфраструктурасын тәшкил итүче оешмаларга микрозаемнар бирүче" сүзләренә алмаштырырга<br>Replacement quotation repeats the same financial noun with Tatar plural, as in zayomnar at 7087. |
| [12,148 · 14](../batch-13/findings.tsv#L48) | sent_012534 | <code>Лигачев</code> | <code>Ligaçev</code> | <code>Ligaçov</code> | Комитеты секретарьлары Л. Н. Зайков һәм Е. К. Лигачев, СССР тышкы эшләр министры Э. А. Шеварднадзе, СССР<br>Initials and office identify Егор Кузьмич Лигачёв. Dotted ё after ч is written o as in Фомичев. |
| [13,989 · 21](../batch-14/findings.tsv#L423) | sent_014390 | <code>Ревовканы</code> | <code>Revovkanı</code> | <code>Ryovovkanı</code> | аның оборонасының көчле итеп ныгытылган терәк пунктлары Скобиевканы, Ревовканы, Золатаревканы, Серебрянаяны, Федоркины, Дмитровканы һәм Протопоповканы алдылар<br>The parallel December 1943 report gives РЁВОВКА in the same seven-place sequence. Recover yo after р and retain the accusative ны. It also confirms ё in Золатаревканы and plain е in Федоркины. |
| [14,133 · 21](../batch-15/findings.tsv#L68) | sent_014535 | <code>Флера</code> | <code>Flera</code> | <code>Flyora</code> | башында бер конференциядә КФУ профессорлары Миркасыйм Госманов һәм Флера Сафиуллина белән танышканнан соң, бик тиз татарчага өйрәнеп<br>The KFU profile of this linguist prints ФЛЁРА in its Tatar heading. The professorship and surname match. Use yo. Row 9099 concerns a different surname. |

**Additional occurrences for review**

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context |
|---|---|---|---|---|---|
| [168 · 31](../../../data/training.jsonl#L168) | sent_000219 | `Флера` | `Flera` | `Flyora` | Булатова, Илдус Гыйләҗев, Флера Гыйззәтуллина, Салисә Гәрәева |
| [259 · 7](../../../data/training.jsonl#L259) | sent_000329 | `Флера` | `Flera` | `Flyora` | Исхакый, Барлас Камалов, Флера Тарханова, Кояш Тимбикова |
| [932 · 23](../../../data/training.jsonl#L932) | sent_001070 | `Флера` | `Flera` | `Flyora` | Зиннур Хөснияр, шагыйрьләрдән Флера Гыйззәтуллина, Шәмсия Жиһангирова |
| [9,618 · 23](../../../data/training.jsonl#L9618) | sent_009978 | `Флера` | `Flera` | `Flyora` | Мөхәммәтҗанов, Марсель Әхмәтҗанов, Флера Баязитова кебек күренекле |
| [12,964 · 11](../../../data/training.jsonl#L12964) | sent_013358 | `Флера` | `Flera` | `Flyora` | фәннәре докторы, профессор Флера Сәйфулина, доцент Олег |
| [27,475 · 16](../../../data/training.jsonl#L27475) | sent_027923 | `Флера` | `Flera` | `Flyora` | бүлеге мөдире, профессор Флера Сәйфулина, шул ук |

**Evidence for each reading**

- The [biography of Мария Ивановна Рожнёва](https://ru.wikipedia.org/wiki/Рожнёва,_Мария_Ивановна) matches the occupation and mill in 10,045. The [encyclopedia entry on Венёв](https://old.bigenc.ru/domestic_history/text/3800157) identifies the district in Tula Oblast at 10,707. [Егор Кузьмич Лигачёв](https://old.bigenc.ru/domestic_history/text/6023721) matches the initials and office in 12,148.
- At 11,531 the first quote and its replacement use the same financial noun. The [dictionary reading заём](https://gramota.ru/spravka/vopros/275635) and the card’s `zayom` support `mikrozayomnar`. All ten standalone occurrences of заемнар use `zayomnar`.
- At 13,989 the [December 1943 report](https://www.soldat.ru/doc/sovinfburo/1943/1943_12.html) prints РЁВОВКА between СКОБИЕВКА and ЗОЛАТАРЁВКА in the same list. Only Ревовканы changes.
- [KFU, p. 170](https://kpfu.ru/portal/docs/F_207238561/Tatarica_1_10__2018.pdf#page=170) identifies Флёра Сафиуллина at 14,133. For the other professor in 12,964 and 27,475, [Мәгариф, p. 8](https://magarif-uku.ru/files/uploads/documents/2024/12/4/eea8af590be54f1ea423c343cee649a0.pdf#page=8) gives Флёра Сәгыйть кызы Сәйфулина in a list of Tatar literature faculty. [Tatarica](https://tatarica.org/tat/razdely/nauka/personalii/sajfulina-flera-sagitovna) uses undotted е. Retain the distinct surnames in each row.
- The two poetry contexts at 168 and 932 match [Флёра Гыйззәтуллина in Казан утлары](https://kazanutlary.ru/images/uploads/ckeditor/pdf/61d6f2af7cf3a_ky09-21.pdf#page=68). The Chistay list at 259 matches [Флёра Тарханова](https://sptatar.com/tarhanova-flera/). The field research at 9,618 matches [Флёра Баязитова in the Academy publication](https://antat.ru/ru/iyli/publishing/book/2021/%D0%9C%D0%9C%D0%9C-%D0%A7%D0%B5%D0%BB%D1%8F%D0%B1%D0%B8%D0%BD%D1%81%D0%BA-2021.pdf#page=134).

**No change proposed.** The source already has Флёра and the target has `Flyora` at 9,099. Seven other occurrences lack sufficient evidence for the individual. Keep the printed reading `Flera` at 346 (sent_000429), 1,595 (sent_001773), 3,208 (sent_003467), 3,730 (sent_004002), 7,598 (sent_007933), 17,629 (sent_018048) and 20,389 (sent_020822) pending stronger evidence. These comparisons do not extend coverage.

<a id="c12"></a>

## C12 · Personal initials, publication titles and abbreviations

**13 clear findings and 6 supplemental occurrences applied across 14 sentences.** [Verified changes](C12-applied.json). [All 19 positions](C12-comparison.tsv).

Use [the expanded name or phrase](../../../DATASET_CARD.md#L355) to choose each initial under §§15–16, 19–20, 30–31 and 88. Preserve [source punctuation and spacing](../../../DATASET_CARD.md#L400). Count the two initials of К. Г. Латыфский separately in each sentence.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [10,133 · 43](../batch-11/findings.tsv#L29) | sent_010498 | <code>В</code> | <code>V</code> | <code>W</code> | ғаскәренә қаршы барлығы 200 мең ғаскәр хәзерләнде &#91;«Сугыш бәйрәме», «В<br>The bibliography identifies Сугыш бәйрәме in Вакыт, issue 1027 of 1912. The newspaper is Waqıt, hence W. Preserve the period. |
| [10,394 · 2](../batch-11/findings.tsv#L93) | sent_010763 | <code>К</code> | <code>K</code> | <code>Q</code> | Уральскида К. Мотыйгый оештырган газета-журналларда алган акча белән чагыштырганда (К<br>The periodicals in Uralsk identify Камил Мотыйгый. Compare full Qamil Motıyğıy at 25309. The personal initial follows the Tatar name. |
| [10,394 · 10](../batch-11/findings.tsv#L94) | sent_010763 | <code>К</code> | <code>K</code> | <code>Q</code> | К. Мотыйгый оештырган газета-журналларда алган акча белән чагыштырганда (К. Мотыйгый истәлекләреннән Г. Тукайның баштарак типографиядә наборщик булып<br>The cited memoirs belong to the same Камил Мотыйгый. Match the first mention and Qamil at 25309. |
| [11,814 · 24](../batch-12/findings.tsv#L266) | sent_012199 | <code>К</code> | <code>Q</code> | <code>K</code> | бәя алган рус теленең ике томлы сүзьясалыш сүзлеге, К.Г. Ишбаев һәм З.К. Ишкилдина төзегән башкорт<br>Dictionary coauthor Кәрим Ғайса улы Ишбаев. Bashkir distinguishes К from Ҡ. First initial should be K. The second is correctly Ğ. |
| [11,814 · 29](../batch-12/findings.tsv#L267) | sent_012199 | <code>К</code> | <code>Q</code> | <code>K</code> | томлы сүзьясалыш сүзлеге, К.Г. Ишбаев һәм З.К. Ишкилдина төзегән башкорт теленең сүзьясалыш сүзлеге үрнәк булды<br>Library catalog gives З. К. Ишкилдина in Bashkir, where Ҡ would signal Q. Patronymic Каримовна in the Russian catalog corroborates identity. |
| [11,912 · 3](../batch-12/findings.tsv#L329) | sent_012297 | <code>К</code> | <code>Q</code> | <code>K</code> | Бәширов Ф. К. Г. Ибраһимовның «Адәмнәр» повестында халык фаҗигасе / Ф.К<br>The Writers’ Union gives the literary scholar's name as Фәрит Кәрим улы Бәширов. Patronymic Kärim requires K in the opening citation. Following Ğ belongs to Ğalimcan İbrahimov. |
| [11,912 · 11](../batch-12/findings.tsv#L330) | sent_012297 | <code>К</code> | <code>Q</code> | <code>K</code> | К. Г. Ибраһимовның «Адәмнәр» повестында халык фаҗигасе / Ф.К. Бәширов // Галимҗан Ибраһимов һәм хәзерге заман: Тууына 115 ел<br>Same author credited after the slash. Preserve tight punctuation F.K. and use K for Kärim as in the opening reference. |
| [12,485 · 19](../batch-13/findings.tsv#L169) | sent_012872 | <code>К</code> | <code>K</code> | <code>Q</code> | төзүчеләр коллективы исеменнән "Камгэсэнергострой" ААЖ генераль директоры ярдәмчесе К. Г. Латыфский, Социалистик Хезмәт Герое Р. И. Җәләев<br>The construction company officer is Камиль Гакильевич Латыфский. Tatar Камил gives Qamil in 1194 and 2462. Compare the same initials in 17584. |
| [12,485 · 20](../batch-13/findings.tsv#L170) | sent_012872 | <code>Г</code> | <code>G</code> | <code>Ğ</code> | коллективы исеменнән "Камгэсэнергострой" ААЖ генераль директоры ярдәмчесе К. Г. Латыфский, Социалистик Хезмәт Герое Р. И. Җәләев, Ветераннар<br>Row 2462 spells out Гакыйльевич as Ğaqıylyeviç for this officer. Compare 17584. The second Г in this sentence already matches Габдрахмановна at 258. |
| [13,240 · 6](../batch-14/findings.tsv#L79) | sent_013636 | <code>В</code> | <code>V</code> | <code>W</code> | Ш. Балли, В. В. Виноградов, В. Х. Хаков кебек галимнәр әйтелмәләрне, төзелеш һәм мәгънә<br>The linguistic journal expands В. Х. Хаков to Вахит Хөҗҗәт улы. Waxit gives W under §§30–31. Keep both V initials of Vinogradov. |
| [13,242 · 2](../batch-14/findings.tsv#L80) | sent_013638 | <code>Г</code> | <code>Ğ</code> | <code>G</code> | Мөхәрләмова Г.Н., Татарстан Республикасы Фәннәр академиясенең Тел, әдәбият һәм<br>The Academy identifies this Institute scholar as Гөлназ Мөхәрләмова. G from Göl follows §15. |
| [13,526 · 2](../batch-14/findings.tsv#L200) | sent_013922 | <code>В</code> | <code>V</code> | <code>W</code> | К.В.Закированың “Балачак аланы” китабына кертелгән хикәяләр һәм әкиятләрне<br>The anthology bibliography identifies the compiler and the Tatar encyclopedia expands her name to Кафия Вәли кызы. Вәли gives W under §31. |
| [13,722 · 19](../batch-14/findings.tsv#L285) | sent_014121 | <code>КУП</code> | <code>QUP</code> | <code>KUP</code> | арттыру программаларын кертү; Тренерлар, эксперт һәм белгечләр катнашында КУП ләр (кече һәм урта предприятиеләр) өчен укыту-өйрәтү форумнары<br>The immediately following expansion begins кече, hence K. Compare 24997 with the same expansion and mismatch. Review the detached plural ләр separately. |

**Additional occurrences for review**

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context |
|---|---|---|---|---|---|
| [6,362 · 21](../../../data/training.jsonl#L6362) | sent_006675 | `В` | `V` | `W` | саду» һәм К. В. Закирова, Р. А |
| [16,057 · 5](../../../data/training.jsonl#L16057) | sent_016468 | `В` | `V` | `W` | вакытында тел галиме В.Х. Хаков билгеләп |
| [17,584 · 20](../../../data/training.jsonl#L17584) | sent_018003 | `К` | `K` | `Q` | белән идарә итүчесе К. Г. Латыфский һәм |
| [17,584 · 21](../../../data/training.jsonl#L17584) | sent_018003 | `Г` | `G` | `Ğ` | идарә итүчесе К. Г. Латыфский һәм җәмәгатьчелек |
| [20,079 · 28](../../../data/training.jsonl#L20079) | sent_020512 | `В` | `V` | `W` | Тенишевка, рецензент профессор В. Х. Хаковка зур |
| [24,997 · 19](../../../data/training.jsonl#L24997) | sent_025443 | `КУП` | `QUP` | `KUP` | һәм белгечләр катнашында КУП ләр (кече һәм |

**Evidence and comparisons**

- The [article bibliography, p. 16](https://ft.antat.ru/uploads/77747659d487c7d352-%D0%A4%D0%A2-2023-4-%D0%A2%D0%B5%D0%BA%D1%81%D1%82%D0%BE%D0%B2%D1%8B%D0%B9_%D0%B1%D0%BB%D0%BE%D0%BA%281%29_compressed.pdf#page=16) expands В. at 10,133 to Вакыт, issue 1027. W comes from Waqıt. [Tatarica](https://tatarica.org/tat/razdely/sredstva-massovoj-informacii/shheslr/motyjgyj-kamil-motyjgulla-uly) identifies the publisher Камил Мотыйгый at 10,394. Compare Qamil at 25,309.
- The [Bashkir account](https://bashgazet.ru/articles/sh-khest-r/2022-02-08/tu-an-telg-yk-l-uy-y-2684121) gives Кәрим Ғайса улы Ишбаев. The [dictionary catalog](https://search.rsl.ru/ru/record/01007859394) gives К. Ғ. Ишбаев and З. К. Ишкилдина. Both use Bashkir К at 11,814. [The Writers’ Union](https://sptatar.com/b-shir-f-rit/) identifies Фәрит Кәрим улы Бәширов at 11,912. The next Г. introduces the writer Галимҗан Ибраһимов.
- The [construction industry minutes, p. 5](https://sros-rt.ru/files/Protokol/protokol_16_10.04.19.pdf#page=5) give the officer’s name and employer. Use Qamil and Ğaqıylyeviç from 2,462 for 12,485 and 17,584.
- [Tatarica](https://tatarica.org/tat/razdely/nauka/personalii/hakov-vahit-hozyatovich) identifies linguist Вахит Хөҗҗәт улы Хаков. Initial W follows Waxit in 8,153 and 20,969. It agrees with 4,167, 4,603 and 16,852. In 13,240 preserve both initials of В. В. Виноградов. At 20,079 keep the dative on Хаковка.
- The [Academy journal, p. 172](https://ft.antat.ru/uploads/77747659d487c7d352-%D0%A4%D0%A2-2023-4-%D0%A2%D0%B5%D0%BA%D1%81%D1%82%D0%BE%D0%B2%D1%8B%D0%B9_%D0%B1%D0%BB%D0%BE%D0%BA%281%29_compressed.pdf#page=172) identifies Гөлназ Мөхәрләмова in 13,242. Use G from Gölnaz. The P initials in the same row are in C14.
- [Мәгариф](https://magarif-uku.ru/news/teachers-room_tt/kuneller-maturlygyn-tudyruchy-ijat) links the compiler of Балачак аланы to Кафия Вәли кызы Закирова. A [preschool bibliography](https://www.doshkolnik.ru/osen/proektnaya-rabota-osennie-prichudy.html) matches all three editors in 6,362. Change only V to W for Wäli there and in 13,526. Keep the two V initials of Гербова in 6,362.
- The 2023 and 2022 notices at 13,722 and 24,997 both spell out кече һәм урта предприятиеләр. Use K from keçe. Preserve the space before ләр pending [S44](source-review.md#s44). The other abbreviation ГМЧ has a separate [J12 question](judgment.md#j12). Comparisons do not extend scan coverage.

<a id="c13"></a>

## C13 · Letters from other scripts in words and headings

**9 clear findings and 9 supplemental occurrences applied across 18 sentences.** [Verified changes](C13-applied.json). [All positions and approved source and target forms](C13-comparison.tsv).

**Approved scope.** Correct 16 Latin targets while retaining the printed lookalikes, following [the earlier decision for һəp and other mixed-script words](../review-6-10/clear.md#c18). This revises the initial suggestion to repair both fields at 11,817 and 11,825. For 13,218 and 13,515 only, repair the foreign Cyrillic letters in the source as described in the [source repair policy](../../../DATASET_CARD.md#L1054). Their Latin forms are already correct. No change to punctuation or word boundaries.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [10,765 · 14](../batch-11/findings.tsv#L172) | sent_011138 | <code>ǝ</code> | <code>ǝ</code> | <code>ä</code> | бурычлар кысаларында грамоталы һәм квалификацияләнгән эштә генә түгел, ǝ иҗтимагый яктын үзен күрсәтү ихтыяҗында да күренә, бу<br>After генә түгел this is the contrasting conjunction ә, printed as Latin turned e. The target should use ä. Compare the less certain occurrence at 10056. |
| [11,002 · 25](../batch-12/findings.tsv#L4) | sent_011378 | <code>COBET</code> | <code>COBET</code> | <code>SOVET</code> | һәм үткәрү тәртибе турындагы нигезләмәгә үзгәрешләр кертү хакында<br>COBET АЗЕЕВСКОГО СЕЛЬСКОГО ПОСЕЛЕНИЯ НОВОШЕШМИНСКОГО МУНИЦИПАЛЬНОГО РАЙОНА РЕСПУБЛИКИ ТАТАРСТАН<br>The five Latin lookalikes stand for СОВЕТ at the start of the Russian council heading. The district document confirms Совет Азеевского сельского поселения. Compare TACC → TASS in the card and COBET in 11123. |
| [11,123 · 3](../batch-12/findings.tsv#L38) | sent_011501 | <code>COBET</code> | <code>COBET</code> | <code>SOVET</code> | РЕСПУБЛИКА ТАТАРСТАН COBET Нижнеалькеевского сельского поселения Алькеевского муниципального района Адрес: 422881, РТ<br>The Russian half of the bilingual heading has Latin lookalikes for СОВЕТ. The second half explicitly supplies СОВЕТЫ, SOVETI. Match 11002. |
| [11,234 · 2](../batch-12/findings.tsv#L77) | sent_011614 | <code>hәp</code> | <code>häp</code> | <code>här</code> | Биредә hәp төрле идеология, политик азатлыклар турында һәр төрле фикер<br>Both later instances of һәр төрле in this sentence identify the first mixed-script sequence. The Latin p stands for Cyrillic р. |
| [11,817 · 17](../batch-12/findings.tsv#L269) | sent_012202 | <code>hәp</code> | <code>häp</code> | <code>här</code> | февральгә үтәргә, планнан тыш 880 мен сумлык продукция бирергә, hәp эшченең продукция бирүен 15 процентка күтәрергә, эшләп чыгарыла торган<br>Mixed script. Latin p stands for Cyrillic р in һәр эшченең. Keep the same source treatment as 11,234 and change only the target. |
| [11,825 · 10](../batch-12/findings.tsv#L270) | sent_012210 | <code>ae</code> | <code>ae</code> | <code>ayı</code> | станцияләрендә, мәсәлән, ТЭЦ буенча гына да, бу елның 9 ae эчендә 10.000 тонна ягулыкның артык. тотылуы Жебек фактлар белән<br>Latin lookalikes of Cyrillic ае after the numeral in the time expression 9 ае эчендә. Read ае as the possessive of ай, as in 11817. Preserve the source glyphs. |
| [12,887 · 24](../batch-13/findings.tsv#L366) | sent_013281 | <code>copay</code> | <code>copay</code> | <code>soraw</code> | Искәрмә N п/п Проектның исеме яки формалаштырылган copay № п/п Тәкъдимнең тексты Катнашучы экспертның Ф.И<br>The table contrasts a project title with a formulated question and opens with сораулар. All five Latin characters visually reproduce Cyrillic сорау. Use soraw in the target as at 17,256, retaining the source glyphs. |
| [13,218 · 25](../batch-14/findings.tsv#L75) | sent_013614 | <code>ҳатын-кызларга</code> | <code>xatın-qızlarğa</code> | <code>xatın-qızlarğa</code> | төрле файда бирер: ул яллы эшчеләргә һәм кол ҳатын-кызларга үз хәлләрен аңларга, үз «тормышларына» әйләнеп карарга, шул<br>The earlier хатын-кызларның confirms Cyrillic х for the foreign ҳ. Repair the source to хатын-кызларга only. Both target components already read correctly. |
| [13,515 · 9](../batch-14/findings.tsv#L192) | sent_013911 | <code>Міфтахов</code> | <code>Miftaxov</code> | <code>Miftaxov</code> | Кызыл яр» (председателе иптәш Әхмәтҗанов), «Герой» (председателе иптәш Міфтахов), «Яна коч» (председателе иптәш Дәүләтшин), «Трудовия» (председателе иптәш<br>Substitute Cyrillic и in Мифтахов for the foreign і in this Tatar name. Target already matches. |

**Additional occurrences for review**

| Row · word | Sample ID | Printed source | Current | Proposed | Context |
|---|---|---|---|---|---|
| [2,030 · 18](../../../data/training.jsonl#L2030) | sent_002237 | `һәp` | `häp` | `här` | әкрен генә сөйли, һәp төрле яхшылыкларны эшләргә |
| [16,894 · 32](../../../data/training.jsonl#L16894) | sent_017307 | `ǝ` | `ǝ` | `ä` | инфраструктурасы объекттларын финанслауга, ǝ инвесторлар акчасын – туристлык-рекреация |
| [17,256 · 22](../../../data/training.jsonl#L17256) | sent_017674 | `copay` | `copay` | `soraw` | алган тәэсирләре турында copay биргәч, ул үзенең |
| [19,369 · 22](../../../data/training.jsonl#L19369) | sent_019801 | `ǝ` | `ǝ` | `ä` | торган көннәргә кертелә, ǝ Россия Федерациясе территориясенә |
| [20,004 · 17](../../../data/training.jsonl#L20004) | sent_020437 | `ǝ` | `ǝ` | `ä` | искереп төшеп калган, ǝ фольклор әсәрендә сакланган |
| [22,336 · 6](../../../data/training.jsonl#L22336) | sent_022776 | `hәp` | `häp` | `här` | авылында 18 яшькә җиткән hәp гражданнан 300 сум күләмендә |
| [22,352 · 45](../../../data/training.jsonl#L22352) | sent_022792 | `һәp` | `häp` | `här` | гомуми мәйданының гаиләнең һәp әгъзасына 18 кв. м |
| [25,074 · 28](../../../data/training.jsonl#L25074) | sent_025520 | `ǝ` | `ǝ` | `ä` | да соңга калмыйча, ǝ ревизия нәтиҗәләре буенча |
| [25,913 · 22](../../../data/training.jsonl#L25913) | sent_026360 | `сopay` | `sopay` | `soraw` | эчендә аның турында сopay кергән вазыйфаи затка |

**Evidence and comparisons**

- The [Azeevo council heading, p. 1](https://pravo.tatarstan.ru/file/npa/2022-03/955534/npa_955535.pdf#page=1) confirms СОВЕТ and the street address in 11,002. In 11,123 the parallel Tatar heading contains СОВЕТЫ. Use SOVET as in the [TACC precedent](../../../DATASET_CARD.md#L1046).
- In 2,030, 22,336 and 22,352 the surrounding phrases mean every kind, each citizen and each family member. The different mixtures of Latin and Cyrillic letters spell һәр. Compare the correct targets at 1,095, 6,187, 18,021 and 25,980.
- The contrasting conjunction ә connects public and investor funds (16,894), outbound and return travel (19,369), lost and preserved language features (20,004), and disciplinary deadlines (25,074). Under §2 it gives ä. At 10,056 the connection between clauses is less clear, so [S27](source-review.md#s27) remains open.
- In 17,256 the writer asks a student a question. In 25,913 two earlier instances of сорау confirm the reading of сopay, whose first letter is Cyrillic. For 11,825 use [the possessive ending](../../../DATASET_CARD.md#L143) in ай → ае → ayı.
- The two source-only repairs are ҳ → х in the first component of хатын-кызларга and і → и in Мифтахов. Preserve the hyphen and the second component кызларга. Other source questions in the same sentences remain separate. Comparison does not extend coverage.

<a id="c14"></a>

## C14 · Lookalike initials and abbreviations

**8 clear findings and 3 supplemental occurrences applied across 8 sentences.** [Verified changes](C14-applied.json). [All 11 positions and approved forms](C14-comparison.tsv).

**Approved scope.** Change the Latin targets only. Preserve the printed letters, spaces and punctuation in the source, including at 12,190 and 13,700 where the initial audit suggested source changes. Follow the card on [initials](../../../DATASET_CARD.md#L400), [mixed scripts](../../../DATASET_CARD.md#L448) and [ТР](../../../DATASET_CARD.md#L854). The comparison file leaves token indices blank for four initials outside SQLite annotation spans. Their source and target offsets identify them individually.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [11,467 · 45](../batch-12/findings.tsv#L144) | sent_011848 | <code>Α</code> | <code>Α</code> | <code>A</code> | С. Вольфсон, Р.Г. Гаджиев, И.И. Гыйльметдинов, Α.Π<br>First Greek initial at the end of a Cyrillic list of deputies. Treat as А and give Latin A without expanding a missing surname. |
| [11,467 · 46](../batch-12/findings.tsv#L145) | sent_011848 | <code>Π</code> | <code>Π</code> | <code>P</code> | Вольфсон, Р.Г. Гаджиев, И.И. Гыйльметдинов, Α.Π<br>Paired Greek pi is the lookalike of Cyrillic П in the second initial. Use Latin P and preserve the stop. |
| [12,190 · 6](../batch-13/findings.tsv#L63) | sent_012576 | <code>E</code> | <code>E</code> | <code>Y</code> | КПССның Москва шәһәр комитеты секретаре E. A. Фурцева, СССР фәннәр Академиясе Президенты А. Н<br>Latin E in E. A. Фурцева represents Cyrillic Е. Compare Y. A. at 1083, 3310 and 6160 and expanded Yekaterina Alekseyevna at 22799. Read the initials as Е. А. and render Y. A. The second Latin initial already reads A. |
| [12,234 · 31](../batch-13/findings.tsv#L85) | sent_012620 | <code>TP</code> | <code>TP</code> | <code>TR</code> | сулау юлы белән балигъ булмаганнарны куллануга җәлеп итү<br>TP КоАП 2.21 статьясы<br>Latin lookalikes of ТР precede the code abbreviation. Compare ТР КоАП → TR KoAP at 29182. Read P as Cyrillic Р, as with other mixed-script initialisms. |
| [12,410 · 24](../batch-13/findings.tsv#L145) | sent_012796 | <code>TP</code> | <code>TP</code> | <code>TR</code> | һәм кеше иминлеге өлкәсендә күзәтчелек буенча федераль хезмәтнең TP идарәсе мәгълүматларына караганда, хәзерге вакытта 385 мең кешегә прививка<br>The regional branch of the federal agency takes ТР, Татарстан Республикасы. Read Latin P as Cyrillic Р, as in 12234 and the card’s mixed-script initials. |
| [13,242 · 36](../batch-14/findings.tsv#L84) | sent_013638 | <code>P</code> | <code>P</code> | <code>R</code> | әдәбиятын чит әдәбият буларак укытуның актуаль проблемалары / төз.: P.P. Шәмсетдинова, Р. Ф. Фәттахова, Л.Г.Гыйләҗева<br>First Latin P stands for Cyrillic Р. A parallel Academy bibliography gives Р.Р. for this compiler. |
| [13,242 · 37](../batch-14/findings.tsv#L85) | sent_013638 | <code>P</code> | <code>P</code> | <code>R</code> | чит әдәбият буларак укытуның актуаль проблемалары / төз.: P.P. Шәмсетдинова, Р. Ф. Фәттахова, Л.Г.Гыйләҗева һ<br>Second Latin P also stands for Cyrillic Р in Р.Р. Шәмсетдинова in the Academy bibliography. |
| [13,700 · 24](../batch-14/findings.tsv#L279) | sent_014099 | <code>P</code> | <code>P</code> | <code>R</code> | штрихлар» дигән мәкаләсе киң әдәби җәмәгатьчелек фикеренчә дә, P. Фәйзуллинның үзенең карашынча да шагыйрь иҗатына багышланган иң<br>Latin P copies Cyrillic Р visually. Full Равил Фәйзуллин at the start identifies the initial. Retain the printed P in the source. |

**Additional occurrences for review**

| Row · word | Sample ID | Printed source | Current | Proposed | Context |
|---|---|---|---|---|---|
| [1,558 · 2](../../../data/training.jsonl#L1558) | sent_001734 | TP | TP | TR | TP мөселманнары Диния нәзарәте. Compare the same institution at 3,203 and 10,386. |
| [1,885 · 22](../../../data/training.jsonl#L1885) | sent_002084 | TP | TP | TR | МКУ TP AMP "Сокол" мәктәбе. The later ТР АМР in this list gives TR AMR. |
| [1,885 · 23](../../../data/training.jsonl#L1885) | sent_002084 | AMP | AMP | AMR | [12,480](../../../data/training.jsonl#L12480) repeats this school listing with МКУ ТР АМР → MKU TR AMR. |

**Comparisons**

- [3,285](../../../data/training.jsonl#L3285) already gives A.P. for the same Greek letters in personal initials. This supports the spelling at 11,467 without identifying the deputy.
- [Фәнни Татарстан, 2018, № 4, p. 110](https://ft.antat.ru/uploads/355245d78dd5cb85ae-%D0%A4%D0%A2-2018-4_compressed.pdf#page=110) lists Р.Р. Шәмсетдинова alongside the same two co-compilers. Compare [4,759](../../../data/training.jsonl#L4759). Preserve the earlier C12 change to G.N. elsewhere in 13,242.
- These corrections cover all four standalone Latin TP occurrences in the baseline. Comparison does not extend sentence coverage.

<a id="c15"></a>

## C15 · Formula labels, numbers and educational notation

**10 clear findings, one S25 address and two supplemental occurrences applied across 8 sentences.** [Verified changes](C15-applied.json). [All 13 positions and approved forms](C15-comparison.tsv).

**Approved scope.** Repair the four ordinals and two oxidation states on both sides. Change only the Latin target for the denominator, the vowel and the five level labels. This revises the initial suggestion to rewrite the source letters in 12,374 and 12,392, following the [mixed-script decision](../../../DATASET_CARD.md#L448) and the existing vowel list at 2,954. Keep all delimiters, spaces and unrelated numbers unchanged. The two /V spans are outside SQLite annotation tokens. Their offsets include the slash.

| Row · word | Sample ID | Cyrillic | Current | Proposed | Context and audit note |
|---|---|---|---|---|---|
| [11,890 · 36](../batch-12/findings.tsv#L316) | sent_012275 | <code>В</code> | <code>V</code> | <code>B</code> | ярышларда һәм башка шундый чараларда катнашучы укучылар саны, В - укучыларның гомуми саны<br>The formula explicitly gives (A/B) &#42; 100%. The second definition denotes total students, the denominator B. Latin V leaves the formula undefined. Preserve matching A. |
| [11,943 · 9](../batch-12/findings.tsv#L345) | sent_012329 | <code>Знче</code> | <code>Znçe</code> | <code>3nçe</code> | елның 7 ноябрендә 10 сәгать 00 минутка Кизләү авылы, Клуб урамы, Знче йорт адресы буенча урнашкан клуб бинасында Татарстан Республикасы<br>Ordinal house number at Клуб урамы. The village library gives 3 on this street. Same meeting series at 5019 and 15766 uses numeral plus suffix. Replace Cyrillic З with digit 3 in both fields, giving 3нче and 3nçe. |
| [12,265 · 9](../batch-13/findings.tsv#L92) | sent_012651 | <code>/V</code> | <code>/V</code> | <code>IV</code> | Ул парга әйләнгәндә шундый күп җылылык йотыла, углерод (/V) оксиды кар сыман массага “коры бозга” әверелә (рәсем<br>First carbon oxide reference. Dry ice identifies the oxidation state as IV. Replace the damaged /V on both sides as in the card. |
| [12,265 · 21](../batch-13/findings.tsv#L93) | sent_012651 | <code>/V</code> | <code>/V</code> | <code>IV</code> | массага “коры бозга” әверелә (рәсем күрсәтелә)&#42;<br>&#42;Табигатьтә углерод (/V) оксиды үсемлекләр,хайваннар, башка вак микроорганизмнар һәм кеше<br>The footnote repeats the same oxide and malformed numeral. Apply the same /V to IV repair as at word 9. |
| [12,374 · 34](../batch-13/findings.tsv#L129) | sent_012760 | <code>y</code> | <code>y</code> | <code>u</code> | белән әйтелүче сүзләрне күбрәк &#91;й&#93; авазы белән әйтү, &#91;y&#93; һәм &#91;а&#93; авазлары бергә килгәндә аларның арасына &#91;в<br>The Academy text gives Cyrillic &#91;у&#93; before &#91;а&#93;. Distinguish the prior consonant &#91;й&#93; → &#91;y&#93; from this vowel. Keep the printed y and use u in the target. |
| [12,392 · 29](../batch-13/findings.tsv#L138) | sent_012778 | <code>H</code> | <code>H</code> | <code>N</code> | авырлык дәрәҗәсе Иң югары балл 1 Сүзнең лексик мәгънәсе 2.1 3 H 1 2 Сүз төркемнәре 4.1 4 H 1 3 Орфоэпик нормалар 9.1 2 H 1 4 Лексик нормалар<br>Difficulty marker for item 1, lexical meaning. The parallel exam key expands Н as нигез. Read H as Cyrillic Н and give N in the target. This is a level, distinct from a variable. |
| [12,392 · 32](../batch-13/findings.tsv#L139) | sent_012778 | <code>H</code> | <code>H</code> | <code>N</code> | югары балл 1 Сүзнең лексик мәгънәсе 2.1 3 H 1 2 Сүз төркемнәре 4.1 4 H 1 3 Орфоэпик нормалар 9.1 2 H 1 4 Лексик нормалар 9.2 3 H 1 5 Грамматик нормалар<br>Difficulty marker for item 2, parts of speech. The parallel exam key expands Н as нигез. Read H as Cyrillic Н and give N in the target. This is a level, distinct from a variable. |
| [12,392 · 35](../batch-13/findings.tsv#L140) | sent_012778 | <code>H</code> | <code>H</code> | <code>N</code> | лексик мәгънәсе 2.1 3 H 1 2 Сүз төркемнәре 4.1 4 H 1 3 Орфоэпик нормалар 9.1 2 H 1 4 Лексик нормалар 9.2 3 H 1 5 Грамматик нормалар 9.3 4 H 1 6 Сөйләм төре<br>Difficulty marker for item 3, pronunciation. The parallel exam key expands Н as нигез. Read H as Cyrillic Н and give N in the target. This is a level, distinct from a variable. |
| [12,392 · 38](../batch-13/findings.tsv#L141) | sent_012778 | <code>H</code> | <code>H</code> | <code>N</code> | Сүз төркемнәре 4.1 4 H 1 3 Орфоэпик нормалар 9.1 2 H 1 4 Лексик нормалар 9.2 3 H 1 5 Грамматик нормалар 9.3 4 H 1 6 Сөйләм төре буларак текст<br>Difficulty marker for item 4, lexical norms. The parallel exam key expands Н as нигез. Read H as Cyrillic Н and give N in the target. This is a level, distinct from a variable. |
| [12,392 · 41](../batch-13/findings.tsv#L142) | sent_012778 | <code>H</code> | <code>H</code> | <code>N</code> | Орфоэпик нормалар 9.1 2 H 1 4 Лексик нормалар 9.2 3 H 1 5 Грамматик нормалар 9.3 4 H 1 6 Сөйләм төре буларак текст<br>Difficulty marker for item 5, grammar. The parallel exam key expands Н as нигез. Read H as Cyrillic Н and give N in the target. This is a level, distinct from a variable. |

**Other occurrences of Знче**

| Row · word | Sample ID | Current pair | Proposed pair | Context and support |
|---|---|---|---|---|
| [14,299 · 10](source-review.md#s25) | sent_014702 | Знче → Znçe | 3нче → 3nçe | Чуаш Тимерлеге авылы, Центральная урамы, Знче йорт. The [school address](https://edu.tatar.ru/nurlat/timerlik/school) confirms number 3. Resolved here and recorded under S25. |
| [23,064 · 9](../../../data/training.jsonl#L23064) | sent_023505 | Знче → Znçe | 3нче → 3nçe | Кизләү авылы, Клубная урамы, Знче йорт. Same village, street and date as 11,943, at a different time. |
| [26,542 · 37](../../../data/training.jsonl#L26542) | sent_026990 | Знче → Znçe | 3нче → 3nçe | хәзерге маддәнең Знче өлешендә. A [parallel charter amendment, §4.2](https://pravo.tatarstan.ru/file/npa/2019-05/370354/npa_370355.pdf#page=2) also removes a reference to part 3 in article 22, part 10. The parallel covers a settlement and this text concerns a district. The number is an editorial inference. |

**Evidence and comparisons**

- The [village library](https://kitap.tatar.ru/ru/site/42317959-20/news/342287/) gives Клубная, 3. The other meetings at 5,019 and 15,766 preserve attached suffixes on house numbers. Apply the [number repair precedent](../../../DATASET_CARD.md#L1054).
- The formula at 11,890 supplies its own denominator. Keep A and change V to B under the [symbol policy](../../../DATASET_CARD.md#L1046). At 12,265 the dry ice passage and its footnote refer to the same oxide. Follow the [paired (IV) repair](../../../DATASET_CARD.md#L1048).
- The [Academy text](https://www.antat.ru/ru/iyli/publishing/book/2024/%D0%9C%D0%9C%D0%9C-%D0%9F%D0%B5%D0%BD%D0%B7%D0%B0-2024.pdf#page=162) identifies [у] before [а]. PDF §§5, 33 and 31 give [u] for that vowel, [y] for the earlier [й], and [w] for the inserted sound already shown correctly.
- The [parallel exam specification, p. 8](https://rcmko.ru/wp-content/uploads/2025/11/GIA-11_Kod_82_Spetsifikatsiya_2026.pdf#page=8) identifies Н as нигез in the difficulty column. PDF §23 gives N. This covers items 1–5 only. The sixth item stops before its level. Comparison does not extend sentence coverage.

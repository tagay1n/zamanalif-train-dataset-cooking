# Dataset audit review

This log preserves the questions and proposals as they were reviewed. The dataset card gives the adopted conventions, and the final audit register records the dispositions of individual cases. [Dataset card](../DATASET_CARD.md#deliberate-departures-from-the-reference) · [Final decisions and group registers](../audit/full_scan/resume.md)

## §65 — Consonants at a Russian loanword’s suffix boundary

**Group 2 approved.** The 703 approved occurrences span 642 sentences. They include 36 instances of `факттагы → faktağı` and one of `фронттагыларның → frontağılarnıñ`. Calendar, uncertain boundary and soft-sign cases remain open. [Approved spellings](../audit/full_scan/group-2-by-form.tsv) · [Soft-sign review](../audit/full_scan/group-2-soft-sign-boundaries.tsv)

Apply §65 when a Russian loan stem ends in two consonants and the suffix begins with the same consonant as the last one in the stem. Reduce the overlap by one consonant. Lexical doubling in the bare stem remains, as in `металл → metall`.

The following examples were identified during discussion. They are starting points for the requested review. Counts cover individual word forms, ignoring capitalization.

| Cyrillic | Current target | Proposed target under §65 | Occurrences | Example ID |
|---|---|---|---:|---|
| фактта | faktta | fakta | 66 | sent_000261 |
| факттагы | fakttagı | faktagı | 36 | sent_000496 |
| пунктта | punktta | punkta | 44 | sent_001442 |
| документта | dokumentta | dokumenta | 23 | sent_000369 |
| тексттан | teksttan | tekstan | 23 | sent_001828 |
| фронттан | fronttan | frontan | 8 | sent_002146 |
| Концертта | Konsertta | Konserta | 3 | sent_001013 |
| заездда | zayezdda | zayezda | 1 | sent_000308 |
| фонддан | fonddan | fondan | 1 | sent_029081 |
| холллардан | xolllardan | xollardan | 2 | sent_001499 |

During review, include the card’s own examples (`съездда → syezda`, `поездда → poyezda`, `металллы → metallı`) and related inflections. Check each candidate’s stem and suffix before applying the change. Review the §58 dative examples separately, since the PDF explicitly gives `bankka` and `tankka` and the card uses `bankqa` and the export uses `tankqa`. Update the card’s “Separators and doubling” row when the approved changes are applied.

## §40 — January

**Group 3 approved and applied.** The 155 occurrences of `гыйнвар` in 144 sentences use `ğinwar` throughout their 19 word forms. Group 69 subsequently resolved the two source variants and the 110 январ- occurrences. [January occurrences](../audit/full_scan/group-3-january.tsv)

## §58 — Dative of Russian loans ending in k or g

Follow the note to §58. Russian loan stems ending in `k` or `g` take dative `-ka` where `-qa` would otherwise be expected. The draft gives `bankka`, `frakka`, `krugka`, `tankka` and `şlakka`. These spellings take precedence over §65 reduction at this boundary.

**Group 4 approved and applied.** The 159 dative corrections span 147 sentences, including ten capitalized occurrences confirmed in context. Group 71 subsequently resolved 39 of the 40 remaining cases. Group 81 resolved РОКка → ROKka. [Approved occurrences and remaining review cases](../audit/full_scan/group-4-datives.tsv)

## Written vowels in кәгазь, фигыль, шигырь and мәшгуль

Apply the dataset’s general written-vowel policy to these four families. The PDF gives `qäğäz`, `fiğel`, `şiğer` and `mäşğül`, but using those stems for every occurrence can override the vowels in the source. Preserve written `а → a`, `ы → ı`, and `у → u` in the relevant positions. Convert each source variant on its own evidence, including `мәшгүл` with written `ү → ü`. Use the usual rules for consonants, soft signs and suffixes.

**Group 1 approved and applied.** The 1,149 written-vowel corrections span 895 released sentences. The SQLite migration updated 118 dictionary reviews and three contextual reviews. Automatic spellings use the same policy. Group 72 subsequently applied the 18 separate сәгать and сәнгать corrections.

## Russian phrase in sent_000916

Group 7 approved three corrections in the quotation `самые тяжелые минуты легкими`. The target is `samıye tyajolıye minutı lyogkimi`. The written ending `-ые` gives `-ıye` in `самые`. The adjectives have the Russian readings `тяжёлые` and `лёгкими`, supported by the parallel Tatar `авыр` and `җиңел`. [Occurrence review](../audit/full_scan/group-7-russian-quotation.tsv)

## Russian ё after ж, ч, ш and щ

**Agreed rule.** When Russian `ё` represents `o` immediately after one of these four consonants, write `жё → jo`, `чё → ço`, `шё → şo` and `щё → şço`. Section 36 gives `щётка → şçotka` directly. Extending this treatment to the other three consonants is a dataset decision. In §33’s `шофёр → şofyor`, the immediately preceding consonant is `ф`, so `yo` still applies.

Apply the same mapping to undotted `е` when the word form and context establish a `ё` reading, as in `зачет / зачёт → zaçot` and `тяжелые → tyajolıye`. Check stress in the specific form. The noun `шёпот` has `o`, while the verb `шептать` keeps `e`. Flag ambiguous surnames and other uncertain readings for individual review. Treat `ц` separately. [Gramota, vowels after Russian sibilants](https://gramota.ru/biblioteka/spravochniki/pravila-russkoy-orfografii-i-punktuatsii/bukvy-o-e-e-posle-shipyashchikh)

Group 6 approved all 61 printed occurrences in 46 sentences. In `лицевой счётка язган саен` (sent_024062), `счётка → sçotqa` preserves the dative of `счёт`. [Group 6 occurrences](../audit/full_scan/group-6-printed-yo.tsv)

During the full scan, collect every explicit occurrence and every plausible undotted counterpart, including inflections, compounds, names and occurrences already matching the rule. Search the Cyrillic source even where the target keeps `e`. At review, show each occurrence’s sentence ID, source, current target, expected target and evidence for the reading. Compare dotted and undotted forms with the same meaning and suffix.

Start with `щётка → şçyotka` (sent_002425), where §36 gives `şçotka`. Compare `счетка → sçotqa` (sent_000430) with `счётка → sçyotqa` (sent_024062). Both should give `sçotqa` if both are the dative of `счёт`. Compare `счет → sçet` (sent_000430) with `счёт → sçyot` (sent_028870) on the same basis. Include `Биржёвка → Birjyovka` (sent_002702), `Чебышев → Çebışyov` (sent_005267) and both spellings of Хрущёв (sent_000244 and sent_004787).

## Dative of Грызлов in appeals

Group 10 approved four occurrence-specific reviews for `Грызловка → Grızlovqa`. All six passages identify Б. В. Грызлов as the recipient. The two tokens annotated together with his initials already had the approved dative. [Six occurrences](../audit/full_scan/group-10-gryzlov-datives.tsv)

## Russian ё printed as е throughout the corpus

Group 11 approved 143 corrections across 110 sentences in the `поселок-` and `поселог-` families. The 11 corresponding occurrences printed with `ё` already use `yo`. In three occurrences of `поселогын`, the approved spelling also aligns the consonant with the attested `posyolog-` stem. Group 12 approved the single `поселыгында` occurrence in sent_016953. The same place and phrase appear with `поселогында` in sent_021526. The reviewed `posyolıgında` applies the undotted `ё` reading and preserves the printed `ы` as `ı`. [Occurrence and comparisons](../audit/full_scan/group-12-settlement-source-variant.tsv) [Proposals and comparison cases](../audit/full_scan/group-11-posyolok.tsv)

Group 13 approved 175 corrections in 146 sentences for `самолет-` and `пулемет-`. §33 gives the bases `samolyot` and `pulemyot`. Two dotted самолет-family forms and one undotted `пулеметка` already use `yo`. [Proposals and comparison cases](../audit/full_scan/group-13-samolyot-pulemyot.tsv)

Group 14 approved three contextual corrections in Russian quotations. Both occurrences of `Все это было бы смешно` use the neuter pronoun `всё` and give `Все → Vsyo`. In `словно бы ее ничего не касалось`, the pronoun is `её` and gives `ее → yeyo`. The five plural examples keep `все → vse`. [All eight pronoun occurrences](../audit/full_scan/group-14-russian-pronouns.tsv)

Group 15 approved extending the card’s `актер → aktyor` spelling to 12 occurrences in 12 sentences. The 25 occurrences of the actor stem include a direct comparison between undotted `актерлары → akterları` and dotted `актёрлары → aktyorları`. Thirteen occurrences already have `yo`. [Occurrence review](../audit/full_scan/group-15-aktyor.tsv)

Group 16 approved the §33 reading `шофёр → şofyor` in all 16 occurrences of the driver word spelled with undotted `е`. These occur in 16 sentences and cover the base, plural, dative, plural dative, and possessive forms. One dotted `шофёр` and two dotted `шофёрны` already use `yo`. [Occurrence review](../audit/full_scan/group-16-shofyor.tsv)

Group 17 approved 61 director-family corrections in 54 sentences. The corpus already has `режиссёр → rejissyor` and the undotted `режиссерлыгында → rejissyorlığında`. The proposals cover 38 base forms, 20 inflected forms and three instances of the compound `кинорежиссер` or its possessive. The search also returned 12 forms of `режиссура`, which has a written `у`. [Occurrence review](../audit/full_scan/group-17-rejissyor.tsv) · [Академос entries for режиссёр and режиссура](https://orfo.ruslang.ru/abc/part/er?end=135395&start=135095)

Group 18 approved 12 corrections in 11 sentences for the conductor word `дирижёр`. All 12 source occurrences print `е`. The spelling follows the card’s `жё → jo` convention, giving `дирижер → dirijor` eight times, `дирижеры → dirijorı` three times, and `дирижерлык → dirijorlıq` once. The wider search also found the airship word `дирижабльдә`. [Occurrence review](../audit/full_scan/group-18-dirijor.tsv) · [Russian dictionary entry for дирижёр](https://ru.wiktionary.org/wiki/дирижёр)

Group 19 approved ten corrections in nine sentences for two words with Russian `-жёр`. Three occurrences of `стажер-` refer to trainees, and seven of `тренажер-` refer to exercise or training equipment. Both source families print `е` throughout. The card’s `жё → jo` convention gives `стажерның → stajornıñ` and `тренажерлар → trenajorlar`. The Russian spelling reference gives both dotted nouns alongside `дирижёр`. [Occurrence review](../audit/full_scan/group-19-stajor-trenajor.tsv) · [Russian spelling rules, §19](https://gramota.ru/biblioteka/spravochniki/pravila-russkoy-orfografii-i-punktuatsii/bukvy-o-e-e-posle-shipyashchikh)

Group 20 approved eight corrections in eight sentences for the common noun `шахтёр` (“miner”). The list of occupations in sent_005244 prints `балыкчылар, шахтерлар`, while the parallel passage in sent_018711 prints `балыкчылар, шахтёрлар` and already gives `şaxtyorlar`. Three dotted occurrences already use the proposed stem. Two quoted `Шахтер` occurrences from the same source name a farm and await separate review. The excerpts do not identify its location. Tatarica records an agricultural enterprise at Коморгузя with the undotted name. [All 13 occurrences](../audit/full_scan/group-20-shaxtyor.tsv) · [Tatarica, Коморгузя](https://tatarica.org/ru/razdely/municipalnye-obrazovaniya/municipalnye-rajony/atninskij/komorguzya)

Group 21 approved 90 corrections in 78 sentences for the word `отчёт` (“report”). The card gives `отчёт → otçot` and all 14 dotted forms in the current export use this reading. Among the undotted forms, 88 have `otçet-` and two have `otçyot-`. The latter are `отчетка → otçotqa` and the joined source form `отчетынтыңлаганнан → otçotıntıñlağannan`. The proposals change only the stem reading, including in the mixed-case `отчетыН → otçotıN`. [All 104 occurrences](../audit/full_scan/group-21-otchot.tsv)

Group 22 approved 47 corrections in 43 sentences for Russian `почёт` (“honour”) and its derivatives. The dotted `Почётлы → Poçotlı` in sent_010668 provides a direct comparison for nine undotted Tatar adjectives. Other occurrences include 31 uses of the noun, six of the Russian adjective `почетный`, and one genitive `Почетного` in a Russian quotation. The proposed change preserves the casing and endings of each occurrence. [All 48 occurrences](../audit/full_scan/group-22-pochot.tsv) · [Russian Language Institute dictionary, почётный](https://ruslang.ru/doc/dictionary/adj-adv_o-p-r-s.pdf#page=159)

Group 23 approved 16 corrections in 15 sentences for `зачёт`. Twelve occurrences refer to a tax or payment offset and four to academic assessment. All 16 print `е`; nine targets currently use `zaçet` and seven use `zaçyot`. Parallel educational passages print `зачет-ларга` in sent_005569 and `зачетларга` in sent_010335; the proposal gives `zaçot-larğa` and `zaçotlarğa`. In sent_009580, `Зачетка яки имтиханга әзерләнгән` uses the Tatar dative, giving `Zaçotqa`. [All 16 occurrences](../audit/full_scan/group-23-zachot.tsv) · [Russian dictionary entry for зачёт](https://ru.wiktionary.org/wiki/зачёт)

Group 24 approved 129 corrections in 101 sentences for the `учёт` family (accounting, record-keeping and registration). All five dotted source occurrences already have `uçot`. The two passages about bookkeeping in sent_006307 and sent_014327 have `бухгалтерия учеты` and `бухгалтерия учёты`, currently giving `uçetı` and `uçotı`. The proposals change 93 instances of `uçet-` and 36 instances of `uçyot-`, including 35 datives and the joined source form `паспортаучетлы → pasportauçotlı`. [All 134 occurrences](../audit/full_scan/group-24-uchot.tsv)

The 35 reviewed datives use occurrence-specific spellings. The dictionary also has an unused `учетка → uçyotka` entry. No released occurrence uses that reading; it remains open for separate dictionary review.

Group 25 approved corrections to 73 words in 58 sentences in the `расчёт` family. Thirteen dotted occurrences already use `rasçot`. Parallel passages in sent_001686 and sent_017792 print `расчётларны чагыштырып тикшерү` and `расчетларны чагыштырып тикшерү`. The proposals cover 69 occurrences of the base noun and its inflections, one `хозрасчет → xozrasçot`, and three plural adjectives `расчетные → rasçotnıye` (with initial capitalization where printed). The adjectives also take the card’s Russian `-ые → -ıye` reading, as in `тяжелые → tyajolıye`. [All 86 occurrences](../audit/full_scan/group-25-raschot.tsv)

Group 26 approved 222 corrections in 154 sentences for the account and counting noun `счёт`, the derivative `счётчик`, and the compound `субсчёт`. In sent_020406, `лицевой счеттагы` previously gave `sçettagı`. In the parallel passage in sent_028870, `лицевой счёттагы` already gives `sçottağı`. All three corrected occurrences of `счеттагы` use both the stem and the suffix from that comparison. The ten dotted occurrences and six undotted datives already use `sçot`. The Russian adjective in `счетовой ордер` (sent_000430) awaits separate review because the stress of this form has not been established. [All 239 occurrences](../audit/full_scan/group-26-schot.tsv) · [Russian Language Institute on the stress alternation in счёт](https://oross.ruslang.ru/article/link/obschyot)

Group 27 approved 95 corrections in 91 sentences for the surname Хрущёв and the housing term хрущёвка. The five occurrences printed with ё already use `şço`. Four datives referring to the person give `Хрущевка → Xruşçovqa`, including the medal addressed to him in sent_009130. Both mentions of brick and panel housing in sent_002147 give `хрущевка → xruşçovka`. [All 100 occurrences](../audit/full_scan/group-27-khrushchev.tsv) · [Presidential Library biography](https://www.prlib.ru/history/619123) · [Zarva’s stress dictionary](https://azbyka.ru/otechnik/Spravochniki/russkoe-slovesnoe-udarenie/24)

Group 28 approved 24 corrections in 16 sentences for the surnames Пугачёв and Чебышёв. Four dotted occurrences already give `Пугачёв → Pugaçov`. In sent_004902 the Tatar genitive `Пугачевның → Pugaçovnıñ` and the Russian genitive `Пугачева → Pugaçova` in a book title refer to the same person. In sent_005267, the full name identifies the mathematician Pafnutiy Lvovich Chebyshev and supports `Чебышев → Çebışov`. The separately printed short form `Пугач → Pugaç` in sent_006639 has no vowel after ч. [All 29 occurrences](../audit/full_scan/group-28-pugachyov-chebyshyov.tsv) · [Tatarica on Пугачёв](https://tatarica.org/ru/razdely/istoriya/novoe-vremya/personalii/pugachyov-emelyan-ivanovich) · [Academic biography of Чебышёв](https://www.mathnet.ru/rus/cheb1509)

Group 29 approved 46 common-noun corrections in 32 sentences for волонтёр, including 20 occurrences of `волонтерлык → volontyorlıq`. Four dotted forms and two words in undotted compounds already use `volontyor`. In sent_008027 both volunteer compounds have this stem, while the intervening `волонтерларын` previously gave `volonterların`. The French Resistance association in sent_023046 (`Комбатан Волонтер`) awaits a separate decision. Tatarica spells its title with ё in the biography of the same veteran. The Russian Centre in Paris spells the association name with э. [All 53 occurrences](../audit/full_scan/group-29-volontyor.tsv) · [Russian–Tatar dictionary](https://1997-2011.tatarstan.ru/files/RusTat_3.pdf#page=12) · [Tatarica](https://tatarica.org/tat/razdely/istoriya/novejshee-vremya/personalii/utyashev-amir-galimzyanovich) · [Russian Centre in Paris](https://crsc.fr/o-vstreche-v-rcnk-s-rossijskimi-naslednikami-uchastnikov-soprotivlenija/?lang=ru)

Group 30 approved 49 corrections in 42 sentences for the loan партнёр. Seventeen occurrences name a partner or partners. The other 32 use the partnership derivative, including seven `партнерлыгы → partnyorlığı` and two `партнерлыгына → partnyorlığına`. In sent_010607, printed `партнёрлык мөнәсәбәтләре` already uses `partnyorlıq`. In sent_022565, `партнерлык мөнәсәбәтләрен` previously used `partnerlıq`. A second dotted comparison, `партнёры → partnyorı`, names a university partner in sent_009949. [All 51 occurrences](../audit/full_scan/group-30-partnyor.tsv) · [Russian Language Institute dictionary](https://ruslang.ru/sites/default/files/doc/normativnyje_slovari/tolkovyj_slovar_chast2_O-Ja.pdf#page=65)

Group 31 approved 45 corrections in 39 sentences for миномёт. All 45 source words print е. There are 36 occurrences of the noun and its inflections, eight forms based on Russian `миномётчик`, and one Tatar agent form, `минометчыларга → minomyotçılarğa`. In sent_002948, the consecutive forms `минометларны, пулеметларны` previously gave `minometlarnı, pulemyotlarnı`. The corrected `minomyotlarnı` follows the same reading of `-мёт` as the previously reviewed `pulemyotlarnı`. [All 45 occurrences](../audit/full_scan/group-31-minomyot.tsv) · [Lopatin’s orthographic dictionary, миномёт and миномётчик](https://thelib.ru/books/lopatin_vladimir/russkiy_orfograficheskiy_slovar_a_n-read-85.html)

Group 32 approved 23 corrections in 17 sentences for the standalone Russian adjective зелёный. The 20 occurrences of `Зеленая → Zelyonaya` include streets and Зеленая Роща. Compare `Зеленая ур.` in sent_003793 with printed `Зелёная ур.` in sent_022852. Two mentions of the newspaper Зеленый Дол give `Зеленый → Zelyonıy`. In sent_002245, the title Опадают зеленые листья gives `зеленые → zelyonıye`, with both the stem reading and the reviewed Russian plural ending. The two dotted adjectives already have the proposed stem. Related participles Озелененные and озелененных are covered in Group 33. [All 25 standalone adjectives](../audit/full_scan/group-32-zelyony.tsv) · [Tatarica on the newspaper Зелёный Дол, p. 152](https://tatarica.org/application/files/4516/4199/0341/RT-2016Tatmedia-.pdf#page=152)

Group 33 approved three corrections in three sentences. The street name in Ak-Chishma appears unsplit in sent_011533 and as `Зе-леная` in sent_014901. The split form gives `Ze-lyonaya`; the occurrence sheet records the edit at the start of `леная`. In sent_005347 and sent_008086 the participle is озеленённый, with ё after н, giving `Озелененные → Ozelenyonnıye` and `озелененных → ozelenyonnıx`. The plural ending in the first form follows the reviewed `-ые → -ıye` rule. The noun in the quoted name in sent_016551 already gives `озеленение → ozeleneniye`. [The three proposals and the noun comparison](../audit/full_scan/group-33-green-split-and-participles.tsv) · [Lopatin’s orthographic dictionary, p. 1508](https://lib.ysu.am/open_books/273744.pdf#page=1508)

Group 34 approved 18 corrections in 18 sentences for the Russian youth noun молодёжь and adjective молодёжный. Fourteen street names give `Молодежная → Molodyojnaya`, one themed tram gives `Молодежный → Molodyojnıy`, and the two genitives give `молодежи → molodyoji`. The mixed-script event name in sent_005598 gives `PROмолодежь → PROmolodyoj`, retaining the uppercase Latin prefix and the reviewed final `j`. The National Youth Council prints the union name in sent_010017 with ё. [All 18 occurrences](../audit/full_scan/group-34-molodyozh.tsv) · [National Youth Council member entry](https://youthrussia.ru/spisok-chlenskikh-organizatsij/obshherossijskaya-obshhestvennaya-organizaciya-rossijskij-soyuz-molodyozhi)

Group 35 approved 41 corrections in 32 sentences for the place name Орёл. The regional capital and the Laishevo District village in sent_002176 and sent_003024 are both attested as Орёл. Thirty-three bare forms give `Орел → Oryol`, five datives give `Орелга → Oryolğa`, and three ablatives give `Орелдан → Oryoldan`. The datives also correct the written Tatar suffix `-га`, as in the paired `Сарапулга → Sarapulğa` and `Сарапулдан → Sarapuldan` in sent_004830. The French surname Орель and the name ВЕРХНЯЯ ОРЕЛЬКА are separate from Орёл. [All 41 proposals and both excluded names](../audit/full_scan/group-35-oryol.tsv) · [City administration](https://www.orel-adm.ru/ru/about/history/) · [Orlovskoye rural settlement plan, p. 10](https://pravo.tatarstan.ru/file/npa/2017-11/181909/npa_181910.pdf#page=10)

Group 36 approved seven corrections in seven sentences for names with Берёзов-. The two mentions of the Sverdlovsk city give `Березовскийдан → Beryozovskiydan`. The officially attested Bavly company name gives `Березовские → Beryozovskie`. The adjective gives `Березовая → Beryozovaya` twice and `Березовый → Beryozovıy` once. The historical passage naming the village near Lekarevka gives `Березовканы → Beryozovkanı`. Eleven occurrences of Березовка already use Beryozovka. The two references to `Березово районыннан` in sent_000489 await separate review: the surrounding place names point to Perm Krai, whose administration names a Берёзовский district, while the source specifically prints Березово. [All 20 occurrences](../audit/full_scan/group-36-beryozov.tsv) · [City library](https://mbukberez.tmweb.ru/ru/regional-studies/history/) · [Agriculture ministry list, p. 15](https://agro.tatarstan.ru/file/pub/pub_4165965.pdf#page=15) · [Village near Lekarevka](https://www.komandirovka.ru/cities/berezivkara/) · [Perm Krai district list](https://admin.permkrai.ru/activities/munitsipalnye-obrazovaniya/munitsipalnye-okruga/)

Group 37 approved fourteen corrections in seven sentences for the occupational noun контролёр with Tatar suffixes. The five bare occurrences and two occurrences of контролеры already give the stem kontrolyor. In sent_001255 the same sentence has `контролер → kontrolyor` and `контролердан → kontrolerdan`; the approved ablative is `kontrolyordan`. The plural and its inflections account for the other thirteen corrections. [All 21 occurrences](../audit/full_scan/group-37-kontrolyor.tsv) · [Russian Language Institute dictionary, p. 385](https://ruslang.ru/sites/default/files/2024-12/ASRYa-4-2.pdf#page=385)

Group 38 approved six corrections in five sentences for the Russian loan ларёк (“kiosk”). Three instances of `лареклар → lareklar` have the same Tatar plural as the explicitly dotted `ларёклар → laryoklar` in sent_011484. In each of the six undotted occurrences the context is a shop or a retail stall. The approved conversion carries `laryok` through the printed Tatar endings. [All seven occurrences](../audit/full_scan/group-38-laryok.tsv) · [Russian Language Institute dictionary, p. 35](https://ruslang.ru/sites/default/files/2025-11/ASRYa-5-1.pdf#page=35)

Group 39 approved five corrections in five sentences for козырёк (“canopy”). Four passages mention canopies alongside entrance doors. The fifth describes signage above an entrance. The dictionary records козырёк for a small canopy above a door. The approved targets use `kozıryok` in the bare form and with the printed Tatar endings. [All five occurrences](../audit/full_scan/group-39-kozyryok.tsv) · [Gramota dictionary](https://gramota.ru/meta/kozyrek)

Group 40 approved five corrections in five sentences for the казённ- family. The four standalone occurrences of казенный give kazennıy, while the same adjective in казенный-либераль already gives kazyonnıy. A parallel passage has казенно-либераль with a different printed ending. Its approved spelling is kazyonno-liberalʼ. The neuter казенное already gives kazyonnoye. [All seven occurrences](../audit/full_scan/group-40-kazyonny.tsv) · [Russian Language Institute dictionary, p. 23](https://ruslang.ru/sites/default/files/2024-12/ASRYa-4-2.pdf#page=23)

Group 41 approved nine corrections in eight sentences for `Кишинев → Kişinyov`, including two occurrences in Яссы-Кишинев. In sent_002209 the city previously gave Kişinev, while its district adjective in the same sentence already gives Kişinyovskiy. The inflected Кишиневы also gives Kişinyovı. The Russian-language city history spells the name Кишинёв. [All eleven occurrences](../audit/full_scan/group-41-kishinyov.tsv) · [City history](https://visit.chisinau.md/ru/istoric/)

Group 42 approved 24 corrections in 19 sentences for призёр (“prizewinner”). All occurrences print the undotted призер and previously gave the stem prizer. In sent_016209 the bare призер occurs twice alongside призерлары for students who placed in an olympiad. In sent_000265 бронза призеры describes an Olympic bronze medallist. The approved targets use prizyor throughout, preserving the printed endings and initial capitalization. [All 24 occurrences](../audit/full_scan/group-42-prizyor.tsv) · [Ozhegov dictionary](https://lexicography.online/explanatory/ozhegov/п/призёр)

Group 43 approved four corrections in four sentences for путёвка. The plural `путевкалар → putyovkalar` occurs twice, and both occurrences of `комсомол путевкасы` give the approved `путевкасы → putyovkası`. Four comparisons already have the same stem, including `путевкаларны → putyovkalarnı` in a passage about distributing vouchers for sanatoriums and rest homes. [All eight occurrences](../audit/full_scan/group-43-putyovka.tsv) · [Ozhegov dictionary](https://lexicography.online/explanatory/ozhegov/п/путёвка)

Group 44 approved five corrections in five sentences for two occupations with an undotted е. Three passages about pilots give лётчик, with the approved stem lyotçik. Two lists of printing workers mention bookbinders alongside typesetters and proofreaders, giving `переплетчиклар → pereplyotçiklar`. Each reading is supported independently by the corresponding dictionary entry. [All five occurrences](../audit/full_scan/group-44-lyotchik-pereplyotchik.tsv) · [Лётчик](https://lexicography.online/л/летчик) · [Переплётчик](https://gufo.me/dict/kuznetsov/переплетчик)

Group 45 approved seven corrections in six sentences for чертёж (“technical drawing”). All seven source words attach a Tatar ending to чертеж. The approved conversion carries the dictionary reading `çertyoj` into each target, including `чертежларның → çertyojlarnıñ` and `чертежларын → çertyojların` in the same passage about checking and approving drawings. [All seven occurrences](../audit/full_scan/group-45-chertyozh.tsv) · [Small Academic Dictionary](https://lexicography.online/explanatory/mas/ч/чертёж)

Group 46 was applied in `4ad97c0`. All five occurrences now use the reviewed гимнастёрка stem, including `гимнастеркалы → gimnastyorkalı`. The comparison against the pre-group export found exactly five changes across 29,551 sentences. [Group 46 occurrences](../audit/full_scan/group-46-gimnastyorka.tsv)

Group 47 was applied in `f194a4f`. The regenerated export contains the 234 approved corrections in 215 sentences, covering 123 source/current/proposed spelling combinations. The 168 held occurrences retain their earlier spellings. The occurrence sheet identifies each edit by sentence and source offset. For the two words split by a printed hyphen, it identifies the component containing the vowel. [Summary by spelling](../audit/full_scan/group-47-by-form.tsv) · [Occurrences and context](../audit/full_scan/group-47-omitted-yo.tsv)

The review reconciles the original undotted-ё findings with the current export and checks additional Russian and Tatar dictionary stems, suffixed forms, split words, and existing `yo` targets after ж, ч, ш and щ. For example, printed `Гёте → Gyote` supports the undotted occurrences, including two inflected spellings. In five occurrences the proposed target also carries the previously reviewed final е of Russian -ые/-ое. The author’s name де-Костер and the dative платежу́ illustrate how a dictionary hit can give the wrong vowel in context. A separate table records the screened letter positions. Coverage is limited by the dictionaries, identifiable stems, and the recoverable source text. [Screened readings](../audit/full_scan/group-47-screened.tsv) · [Orthographic dictionary for Гёте and Кёнигсберг](https://orthographia.ru/orfograf_uk.php?oid=2647)

Earlier deferred occurrences of Шахтер, Волонтер, счетовой and Березово are on hold in this same batch. Other examples include акушер, for which dictionaries record competing readings, and Подберезье, where the local reference identifies the place but leaves the vowel undotted. Biographical records confirm the readings for scientist И. И. Лепёхин and cameraman Алексей Сёмин. [Gramota dictionaries](https://gramota.ru/poisk?mode=slovari&query=акушёр) · [Tatarica on Подберезье](https://tatarica.org/ru/razdely/municipalnye-obrazovaniya/municipalnye-rajony/kajbickij-rajon-1/bolshoe-podbereze) · [Presidential Library on Лепёхин](https://www.prlib.ru/Great_Russia/outstanding_scientists_XVIII/Lepyokhin) · [Documentary Film Museum on Сёмин](https://csdfmuseum.ru/names/210)

The reported example is `поселок → poselok`. When the source means Russian `посёлок` (“settlement”), the expected target is `posyolok`. Locate the occurrence in the released pairs during the full scan. Preserve the printed Cyrillic spelling.

Look for other words with omitted dots, including in privacy-edited pairs, place names, loans and Russian quotations. Search from the Cyrillic words using dictionary forms and dotted variants as leads, including families for which the entire export uses `е`. Verify the reading in the specific grammatical form and sentence. For example, `все` and `всё` can both be printed `все`. Apply the agreed sibilant rule above where relevant.

Bring each suspected mismatch to review with its sentence ID, source word, current target, proposed target and evidence for the reading. Include enough context from the released text to resolve the meaning. Flag uncertain readings separately.

## Russian -ые and -ое endings

Group 48 was applied in `ee8ea70`. The export contains exactly 107 approved ending corrections in 97 sentences. They cover Russian adjectives and participles, titles, settlement names, and a grammar passage quoting the ending itself. Eleven occurrences already received the appropriate ending in earlier groups. The search also found four cases on hold and 224 contextual comparisons. All 125 findings from the original ending scan are accounted for. The wider search contributed ten proposed edits, including historical names ending in -ское. [Summary by spelling](../audit/full_scan/group-48-by-form.tsv) · [Occurrences and context](../audit/full_scan/group-48-russian-endings.tsv)

In `крепостное право`, the eleven occurrences of the adjective give `krepostnoye`. The title `Вожатые 2.0` gives `Vojatıye`. In `пионер вожатые Л. И. Любавина`, a single named leader occupies the role and the Tatar possessive reading stays `vojatıyı`. The same distinction applies to fourteen occurrences of `уполномоченные` in Tatar role descriptions. Two damaged passages and two place names carried over from Group 47 are on hold.

## Group 49 · Tatar possessive е and related forms

Group 49 was applied in `11bbbca`. The export contains exactly 129 approved vowel corrections in 124 sentences. Section 80 gives `крае → krayı`, and the release has that spelling in all 45 occurrences. The 31 inflected occurrences now carry the same stem, as in `краеның → krayınıñ`. The release also gives `строе → stroyı` in 18 occurrences. The corrected export carries that vowel into forms such as `строен → stroyın` and `строеның → stroyınıñ`. All 95 leads from the original possessive-е scan are accounted for. The occurrence sheet includes additional inflections, compounds, and comparisons found by searching the full word index. [Summary by spelling](../audit/full_scan/group-49-by-form.tsv) · [Occurrences and context](../audit/full_scan/group-49-possessive-e.tsv) · [Printed §80 example](../audit/full_scan/pdf-printed-examples.tsv)

The approved occurrences of `маена → mayına` include both the month and oil. The two meanings already share the bare reading `мае → mayı`. In `Мәскәү скульптура мастерское (остаханәсе)`, the gloss identifies a workshop. The seven bare workshop nouns and one dative follow the existing accusative `мастерскоен → masterskoyın`. The occurrence sheet also identifies the single component in `герое-конструктор` and the two joined `буенчаТатарстан` tokens.

There are 145 holds. Tatar publications use both `muzeyı` and `muzeye` for the possessive of музей. Azatlıq also uses both `yubileyı` and `yubileye`. Those families await a decision on whether the dataset should favor one reading. The 308 already-consistent occurrences and eight other lexical comparisons have no proposed edit. [TRT, muzeyı](https://www.trttatar.com/article/e74b29e2c33b) · [Azatlıq, muzeye](https://www.azatliq.org/a/745918.html) · [Azatlıq, yubileyı](https://www.azatliq.org/a/744488.html) · [Azatlıq, yubileye](https://www.azatliq.org/a/742976.html) · [Azatlıq, litseyında](https://www.azatliq.org/a/742646.html)

## Group 50 · Dotted capital İ

Group 50 applied 27 corrections in 21 sentences in commit `4f9dbb9`. The export from the working database matched the verified staging export byte for byte, and a comparison of all 29,551 records confirmed every approved edit and the original manifest. The card gives `И → İ` and `Ы → I`. In `ГИРЕВКАНЫ → GİREVKANI`, the first I takes a dot and the final one represents Ы. The two adjacent И in `ВНИИДАД → VNİİDAD` form one word correction. Four occurrences of the initial `И.` in personal names give `İ.`. Both occurrences of `КИЭПка → KİEPqa` are supported by the bare and genitive forms of the same abbreviation. All 32 capital-И findings from the scan are accounted for at 31 distinct locations. [Summary by spelling](../audit/full_scan/group-50-by-form.tsv) · [Occurrences and context](../audit/full_scan/group-50-capital-i.tsv)

The three `Ильмет → İlmet` proposals also resolve an overlapping soft-sign finding. The register identifies the Tatar village and the corpus prints `Чепкас-Илмәт` in another passage. In the shorter printed form Ильмет, the initial takes dotted İ, the nonseparating soft sign is omitted and the written е stays e. The proposal covers only the second component. [Register entry and parallel passage](../audit/full_scan/evidence.md) · [Bilingual register, entry 1254](https://base.garant.ru/413848686/89300effb84a59912210b23abe10a68f/)

Four occurrences are on hold. АВИА, ВАМИН and ТАИФ are parts of company names. The fourth, ЕГИСТа, is tracked with abbreviations whose initial Е and suffix boundary need a decision. The historical place name `ЮКИ → YUKI` retains its existing reviewed spelling. Historical records also identify Unggi as Yūki. [Attestation of TAIF-NK](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32026D2575) · [Historical index, entry for Unggi (Yūki)](https://www.cia.gov/readingroom/docs/CIA-RDP79-00976A000100070001-1.pdf#page=71)

## Group 51 · Камал in the playwright’s name and the theater named for him

Section 19 (p. 8) gives `Kamal` as an example of к retaining k beside a back vowel. Section 84 (p. 19) identifies the name in context, `Ğ.Kamal isemendäge Tatar däwlät akademiä teatrı`. The approved dataset choice retains Q in all 51 occurrences across 50 sentences referring to Галиәсгар Камал, his theater or a street identified as Г. Камал. The export already has 45 `Qamal`, five `Qamalnıñ` and one `Qamalları`. Azatlıq also uses Q for the theater in Tatar. The remaining cases concern other bearers. [Azatlıq theater report](https://www.azatliq.org/a/821727.html) · [Reference example index](../audit/full_scan/pdf-printed-examples.tsv) · [Theater’s own Latin spelling](https://kamalteatr.ru/upload/iblock/7e3/i0iemmt2jagfh8j1hz4lv81vnyfcjarj/Regulation_2025.pdf#page=2) · [Occurrence list](../audit/full_scan/group-51-kamal.tsv) · [Spelling summary](../audit/full_scan/group-51-by-form.tsv)

The review covers all 96 occurrences of the five exact Cyrillic forms Камал, Камалның, Камаллары, Камалы and Камали in the export. For Шәриф Камал, 26 Q spellings are held and one existing `Шәриф Камалы → … Kamalı` is a comparison to revisit with them. Azatlıq prints `Şärif Qamalnı` in Tatar Latin, while museum literature uses `Sharif Kamal` in English. Four occurrences of the educator Зыя Камали are also held. The reference’s §76 (p. 17) names a different person, `Tabaq Kamali`. Azatlıq writes the educator’s name `Zıya Qamali`, while an English academic title uses `Ziya Kamali`. [Azatlıq on Шәриф Камал](https://www.azatliq.org/a/806359.html) · [Museum literature](https://comcol.mini.icom.museum/wp-content/uploads/sites/9/2021/01/No36jan21.pdf#page=46) · [Azatlıq on Зыя Камали](https://www.azatliq.org/a/742311.html) · [Study of Зыя Камали](https://journals.rcsi.science/2410-0765/article/view/349589)

The other 14 holds cover different people, a stage name, and a street listed without an initial. The occurrence list records the reason for each. The evidence for several people includes Latin spellings in other languages. [Ильяс Камал’s orchestra](https://www.la-primavera.org/news/show/112?lang=en) · [Study of Ринат Камал](https://mtad.humanity.ankara.edu.tr/44MTAD_7-3_GNebiullina52-64.php) · [Әгъзам Камал in Przegląd Tatarski](https://bibliotekatatarska.pl/wp-content/uploads/2015/07/pt24_srodek.pdf#page=23) · [Өмми Камал in the Tatar studies proceedings](https://www.antat.ru/ru/iyli/publishing/book/2021/%D0%A2%D0%B0%D1%82%D0%B0%D1%80%D0%BE%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5-%D1%81%D0%B5%D0%BC%D0%B8%D0%BD%D0%B0%D1%80%20%D0%A1%D0%B1%D0%BE%D1%80%D0%BD%D0%B8%D0%BA.pdf#page=194) · [Камал III name variants](https://commons.wikimedia.org/wiki/Category:Kamal_III)

## Group 52 · The stem юл in hyphenated compounds

Section 33 gives `yul` for юл and contrasts back-vowel `yu` with front-vowel `yü`. The card also gives `юл → yul`. Across 1,070 occurrences of the exact source word or component юл (all cases), 1,065 already have `yul`, `Yul` or `YUL`. Group 52 applied five corrections in five distinct records in commit `a61d87f`, comprising three `юл-төзелеш → yul-tözeleş` and two `юл-тәкъдирләре → yul-täqdirläre`. Each correction changes the vowel in the first component. [Occurrences and context](../audit/full_scan/group-52-yul.tsv)

## Group 53 · Readings of е and я

The original е/я review flagged 16 occurrences. Six already have the expected targets after earlier groups, including самые, Безводное and герое. Two other entries serve as comparisons for Ерыклы. Group 53 applied the eight approved edits in seven records in commit `36892ef`. [Current spellings, proposals and contexts](../audit/full_scan/group-53-e-ya.tsv)

Section 33 gives егет → yeget and ел → yıl. Both stems carry into the printed strings иде-егеттә and елардабашлангыч. The latter refers to recent years and keeps the single written л and the missing space. Both елаучыны occurrences mean someone who cries, consistent with three елау → yılaw and ten елап → yılap comparisons. The context of жыентыклар is book collections, with seven җыентыклар → cıyıntıqlar comparisons. Its initial ж gives j. Настроениедән uses the same stem as настроение → nastroyenie and настроениедә → nastroyeniedä. In the surname Ярцева the proposed initial is Ya. [Bilingual catalog entry for the surname](https://en.cpcl.info/library/bibliography/editors/?letter=y)

Ерыклы occurs three times for one Aksubay settlement, with varying first components. Two records use Yırıqlı. The regional toponymy study discusses the hydronym spelling Йырыклы and includes Седулово – Ерыклы among the resulting settlement names. This supports aligning the third instance with Yırıqlı while retaining its printed Сидулово-. [Tatarstan Academy of Sciences, p. 124](https://www.antat.ru/ru/iyli/publishing/book/2017/%D0%A5%D0%B8%D1%81%D0%B0%D0%BC%D0%BE%D0%B2_%D0%9E.pdf#page=124)

## Group 54 · Hamza in two established stems

Group 54 applied 14 target edits across 13 sentences in commit `dab538e`. Thirteen occurrences of мәсәлә without ь refer to a question, issue or matter. Section 35 gives `mäsʼälä` as a hamza example. The current export has 341 occurrences of the same five inflections with written ь, each with hamza. For example, `мәсәләләрне → mäsʼälälärne` has nine approved occurrences and 209 matching `мәсьәләләрне` comparisons. In sent_013182 and sent_024985 the marked and unmarked Cyrillic stems occur in the same sentence about resolving local issues. The 492 occurrences of мәсәлән (“for example”) are a separate word. [Occurrences and same-form comparisons](../audit/full_scan/group-54-hamza-established.tsv) · [Arabic masʾala, “question”](https://hurqalya.ucmerced.edu/node/4151)

The other correction is `мөэмин-мөэминә → möʼmin-möʼminä` in sent_009571. The current first member already has the mark, and the card gives `мөэмин → möʼmin`. The former spelling of the second member was `möeminä`. The exact Cyrillic form мөэминә has the target `möʼminä` in sent_006160. The review file identifies the second member by its source offset. Other historical hamza candidates remain open for separate review.

## Group 55 · Hamza in кыйраәт, сөаль and Бәраәт

Group 55 applied 19 edits in 15 records in commit `b62928a`, applying the card’s convention for retaining hamza in reviewed Arabic loans. Section 35 supplies the general convention. The mark’s position in these three words comes from the Arabic spelling. Tatar sources attest the words and their senses. These sources leave open how consistently speakers pronounce the stop in everyday Tatar. [Occurrence list with evidence and original-scan status](../audit/full_scan/group-55-lexical-hamza.tsv)

| Tatar stem | Proposed stem | Occurrences | Evidence |
|---|---|---:|---|
| кыйраәт | qıyraʼät | 9 | The source passages concern reading or recitation, including Qurʾan instruction and a book title. Arabic قراءة places the hamza between the vowels represented by a and ä. [Arabic lexical entry](https://en.wiktionary.org/wiki/%D9%82%D8%B1%D8%A7%D8%A1%D8%A9) · [Исхакый, Остазбикә, p. 3](https://isxaki.com/wp-content/uploads/2020/08/17-ostazbika.pdf#page=3) |
| сөаль / сөал- | söʼal | 9 | The contexts explicitly ask or answer questions. Seven contain written ь. The family check also found two occurrences of сөаленә in sent_010183. Остазбикә uses both сөаль and сөаленә on the same page. Arabic سؤال places hamza after the first vowel. [Исхакый, Остазбикә, p. 3](https://isxaki.com/wp-content/uploads/2020/08/17-ostazbika.pdf#page=3) · [Quranic Arabic Corpus, س أ ل](https://corpus.quran.com/qurandictionary.jsp?q=sAl) |
| Бәраәт | Bäraʼät | 1 | The passage names the religious observance, also called Бәраәт кичәсе in Tatar calendars. Arabic براءة places the hamza between the vowels. [Tatar calendar entry](https://tukai-rt.ru/news/kyzykly-ham-faidaly/2023-elda-dini-bairamnar-ham-istalekle-konnar-kalendare) · [Arabic morphological entry](https://corpus.quran.com/wordmorphology.jsp?location=%289%3A1%3A1%29) |

## Group 56 · Hamza in historical мөә- loans

Group 56 applied the approved mark between ö and ä in 16 occurrences across 14 sentences in commit `ee34217`. The Tatar loanword dictionary identifies the words and their senses. Their corresponding Arabic spellings have hamza at that position, and the card already uses this convention in мөәллиф and мөәссир. The evidence supports the etymological spelling under the dataset convention. [Tatar loanword dictionary](https://garap-farsy.narod.ru/mooaa.htm) · [Occurrence list with contexts, holds and comparisons](../audit/full_scan/group-56-moe-hamza.tsv)

| Printed source family | Proposed reading | Occurrences | Evidence in the passage |
|---|---|---:|---|
| мөәзин / мөәззин | möʼäzin / möʼäzzin | 7 | The office of caller to prayer. Arabic مُؤَذِّن. Six forms have one з. The possessive мөәззине keeps its two. [Arabic lexical entry](https://corpus.quran.com/search.jsp?q=lem%3Amu%26a%2A~in+pos%3An) |
| мөәррих | möʼärrix | 3 | Historians, Arabic مؤرخ. All three forms retain the source’s рр. |
| мөәссәсә | möʼässäsä | 3 | Institutions or organizations, Arabic مؤسسة. |
| мөәккәд | möʼäkkäd | 2 | The written adjective modifies constitution and government in sent_006548. The dictionary headword corresponds to Arabic مؤكد. |
| мөәннәс | möʼännäs | 1 | The grammatical feminine, paired with the masculine in sent_001804. Arabic مؤنث. |

Six contracted мәзин or Мәзингә occurrences are held for the separate review. Two passages gloss the occupation as азан әйтүче. The source has a single vowel at this position. The comparison rows include the already marked мөәллиф and мөәссир, the dynasty name мөәххидиннәр and the surname Мозинны. In the dynasty name the corresponding Arabic form al-muwaḥḥidūn has w at the relevant position. [Oxford reference on the Almohads](https://academic.oup.com/reference/62361/reference-article-abstract/554575890)

## Group 57 · Historical тәәссер and тәәссеф, and the name Transoxiana

Group 57 applied the four approved hamza edits in four sentences in commit `ec43c44`. Two references to the poem Тәәссер now give `Täʼässer`, the common noun тәәссерләрен gives `täʼässerlären`, and тәәссеф in a passage about regret gives `täʼässef`. Both printed ә vowels remain in each word. The Arabic nouns تأثّر (being affected, impressions) and تأسّف (regret) place hamza at the vowel junction. The loanword dictionary supplies the meanings; the academic edition of Tuqay’s poem identifies the Cyrillic title. The Latin title `Täässer` is attested both in a literary study and on Speak.Tatar. This is a choice about the dataset’s notation; the sources do not settle the usual Tatar pronunciation. [Arabic–Tatar–Russian dictionary](https://darul-kutub.com/uploads/books/7c651f35d0e010eba08d4fd1586b8169c0faf7fc.pdf#page=172) · [Tuqay’s poem](https://tukai.ru/tt/%D1%82%D3%99%D3%99%D1%81%D1%81%D0%B5%D1%80/) · [Published Latin title](https://kpfu.ru/staff_files/F1953482485/Xlinguae_n1_2015.pdf#page=82) · [Speak.Tatar Latin text](https://speak.tatar/en/lit/tat/text/taasser/?a=latin)

The eight occurrences of the name of Transoxiana remain on hold. Arabic mā warāʾ al-nahr places hamza at the end of warāʾ. In the Tatar sources the junction appears with э or ә. One occurrence spans a folio break. A Tatar literary source confirms the form Мавәраэннәһердә in Заһир Бигиев’s title. We still need to decide whether the dataset should represent a separate vowel alongside the hamza at each written junction. The occurrence table includes both appearances from sent_003491, and records the continuation of the divided word as a comparison. [Encyclopaedia Iranica](https://www.iranicaonline.org/articles/mawara-al-nahr/) · [Writers’ Union of Tatarstan](https://sptatar.com/bigiev-za-ir/) · [Proposals, holds and contexts](../audit/full_scan/group-57-remaining-hamza.tsv)

## Group 58 · The stem демократ- in compounds

Group 58 applied the 41 approved substitutions in 40 sentences in commit `d3e9c77`. The resulting export uses k in all 566 inspected occurrences. The following counts describe the pre-correction export.

That export had 566 occurrences containing демокр, including standalone words, inflected forms and compound components. Of these, 525 use k and 41 in 40 records have q in the same borrowed stem. All 41 are in hyphenated forms of социал-демократ-, including one source with the printed boundary co-циал-. The proposals change only the q of demoqrat to k. They cover 32 forms of демократия, eight genitive plural or possessive forms of демократ, and one демократизмның. [Full occurrences, stored labels and current targets](../audit/full_scan/group-58-demokrat.tsv)

Section 84 prints `Rossiä Liberal’ demokratik partiäse`. The current corpus uses `sotsial-demokratiä` 11 times and `sotsial-demokratlar` 12 times. For the identical source component демократиянең, 21 instances have `demokratiäneñ` and 19 have `demoqratiäneñ`. All 41 flagged tokens already carry the Russian-loan label RL. In hyphenated tokens the converter guesses the origin again for each component. A Tatar-specific letter in the ending selects the native branch and supplies q inside the stem. The loan branch supplies k there. [Reference example index](../audit/full_scan/pdf-printed-examples.tsv) · [University of Turku dictionary](https://finno-ugric-dictionaries.utu.fi/tatfin/2122)

## Group 59 · Stem-final г in borrowed -инг and -лог words

Applied in `297dc19`. The pre-correction export had 329 occurrences with g in the stem and 15 with ğ across these eight families. The regenerated export uses g in all 344. Fourteen have the written ending -ын. Their contexts include financial monitoring, equipment leasing, a theatrical monologue, a Russian preposition, a doctor and two Turkologists. The fifteenth is диалог in the classroom instruction диалог-аңлатмалар төзү. Thirteen targets come from automatic conversion and two from dictionary reviews. The proposed edit replaces only the stem-final ğ in each occurrence. [Full occurrence list and contexts](../audit/full_scan/group-59-loan-final-g.tsv)

The reference prints `krugka` in §58 and `mitingta` in §59. In each, a borrowed stem retains its g when a suffix follows. The corpus itself supplies the closer parallels `мониторингы → monitoringı`, `лизингы → lizingı`, and `рейтингы → reytingı`. The explanatory dictionary gives `dialog` for диалог. [Reference PDF, §§58–59](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf#page=15>) · [Dictionary entry for диалог](https://speak.tatar/en/dict/tat-tat/dialog/)

## Group 60 · Borrowed в in hyphenated compounds

Applied in `9b842e3`. In the prior export 20 compound tokens had w where 436 other occurrences across the inspected families had v. The regenerated export uses v throughout these occurrences. Eight describe Czechoslovakia and preserve the source variants Чех-Словакия and Чехо-Словакия. Six contain социал-шовинизм or социал-шовинист, two contain радио-телевидение, and the four others contain держава, терапевт, фестиваль and штурмовик. All 20 current targets come from automatic conversion.

Section 30 gives v for labiodental [v] in loans through Russian. Section 86 prints `radio-televideniese`, and the corpus has four standalone `телевидениедә → televideniedä` occurrences. For бизнес-фестивальләр the proposed target is `biznes-festivalʼlär`. Section 35 marks soft л after a back vowel in loans, and all seven standalone occurrences of фестивальләр have `festivalʼlär`. [Full occurrences, proposals, labels and contexts](../audit/full_scan/group-60-borrowed-v.tsv) · [Reference PDF, §§30, 35, 86](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>)

## Group 61 · Borrowed к in compounds and конкурсантка

Applied in `fa30000`. The previous export had 19 flagged tokens in 19 sentences across twelve inspected loan families. Eighteen are hyphenated, including some historical or run-together source boundaries. These edits retain the source punctuation, case, and the Tatar endings. The comparison set has 3,009 occurrences with k in the inspected stems. With every proposed surface form there is also a matching Cyrillic form elsewhere in the corpus that supports the target component, including two `активның → aktivnıñ`, five `фабрикаларның → fabrikalarnıñ` and 21 `коммуникацияләре → kommunikatsiäläre`. [Full occurrences, spellings and contexts](../audit/full_scan/group-61-borrowed-k.tsv)

Section 19 prints k before back vowels in borrowed words such as `kosmos`, and §30 supplies the exact spelling `aktiv`. The proposals change 26 instances of q/Q within borrowed stems to k/K. In активның they also restore v. In sent_004048 the contestant had to dismantle and assemble vehicle parts. In the construction конкурсантка … җыярга … туры килгән the person taking the action is in the dative. The proposed `konkursantqa` preserves -qa, as in the other occurrence where the jury asks the contestant questions. Both contextual reviews now supply RL and the same spelling. [Reference PDF, §§19 and 30](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf#page=8>)

## Group 62 · Remaining loan stems and КПСС from the origin audit

Applied in `d700989`. In the prior export, seventeen occurrences in 16 sentences diverged from the stem spellings used by 872 other occurrences in the seven inspected families. Six instances of the Russian noun тревога use ğ where its stem has g (§15). The source contexts refer to an alarm or anxiety, and forms such as тревогасы show the same г before a suffix. The other g proposals concern демагогларның and хореографик. Section 33 specifies yu for medial ю after a soft consonant in Russian loans. This accounts for three occurrences of иллюстратив and one of иллюстрацияләре. For оратор-КПССның the proposed target is orator-KPSSnıñ, matching 71 other occurrences of the same inflected abbreviation. [Reference PDF, §§15, 33 and 86](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>) · [Proposals and all comparison occurrences](../audit/full_scan/group-62-borrowed-stems.tsv)

Three большевик- forms take bolʼşev- (§§30 and 35), matching 400 other members of that family. In большевикка the Group 4 dative -ka stays in bolʼşevikka. The proposed menʼşeviklarnıñ for меньшевикларның follows the corpus convention after front е. Section 35 directly covers softness after back vowels. The other 115 меньшев- family occurrences use menʼşev-, including 25 with this exact plural genitive spelling.

## Group 63 · Tatar components in hyphenated tokens

Applied in `674c25d`. Both references to the economist keep Tugan-Baranovskiy. The review covered every occurrence of the eight flagged Cyrillic word forms as whole words or hyphen-delimited components. Seven reviewed compound spellings labeled U account for nine proposed changes in eight sentences. For the seven affected forms, 2,785 other occurrences use the proposed spelling. These include all 98 comparison occurrences of гыйльми, all 105 of урынга and all 751 of уку. Section 20 prints uqu and §49 prints çığu. In Югары-Исет заводы, the adjective Югары describes the Upper Iset works. The guide likewise writes the adjective with ğ in place names. [Proposals, keeps, stored origins and comparisons](../audit/full_scan/group-63-tatar-components.tsv) · [Reference PDF](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>)

The two RL-labeled occurrences of Туган-Барановский identify the economist in discussions of Marxism. Keep Tugan-Baranovskiy in both passages. A study published in the Kyoto Economic Review uses Tugan-Baranovsky, supporting g in the first component. The other 735 instances examined for туган have ğ. [Kyoto University research repository](https://repository.kulib.kyoto-u.ac.jp/items/0c5a72ff-da0f-428c-9a80-764407ef31a6?locale=en)

## Group 64 · Possessed forms of the Tatar suffix -лык

Applied in `59b4fb5`. The pre-correction corpus-wide search for lıgı found 329 occurrences. In 327 of these, Tatar -лык (-lıq) takes a vowel ending, and the final q alternates with ğ under §20. Section 83 prints Rossiä Telegraf agentlığı. The two other matches, полыгы and поселыгында, have stem consonants and keep their current targets polıgı and posyolıgında. [Reference PDF, §§20 and 83](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>) · [Proposals, controls and sentence contexts](../audit/full_scan/group-64-possessed-lyq.tsv)

Fifteen stored word reviews labeled RL supply all 327 targets in 294 records. Of those occurrences, 293 are forms of министрлык and 22 are агентлыгының. The corpus already has 193 instances of министрлыгы with ğ and 31 of агентлыгы with ğ. The loanword converter recognizes final -лыгы. On министрлыгының and агентлыгының its loan branch reproduces the stored g when another case suffix follows. In sent_028038 the source prints министрлыгың in a citation of a ministry order. The proposal is ministrlığıñ, preserving the written ending. The audit table contains the 827 other examples examined in these noun families.

## Group 65 · Tatar dative -га

Applied in `bdd9ea9`. Among the 23,696 indexed source words ending in га, 231 pre-correction targets ended in plain ga. Of these, 62 are proposed for correction in 55 sentences, 168 keep their current target, and one damaged source, Заклга, is held. The attached table includes a further 120 comparisons. Five references to Орелга already use Oryolğa after Group 35. The spellings of lexical endings and place names such as Волга, Ольга and Рига are preserved. [Occurrence list with sources and contexts](../audit/full_scan/group-65-dative-ga.tsv)

Sixty-one proposals change only the dative g to ğ. Sixty-one targets come from stored word reviews and Данга comes from a contextual review. At least 22 метрга occurrences mean “to/by … metres”, and `м.га → m.ğa` preserves the abbreviated metre and the written dot. In `курганга → kurganğa`, the passage concerns a silage mound, so the stem retains its g. In `гарга кереп` the noun means “cave”. The proposed `ğarğa` represents both the initial Arabic غ and the Tatar dative. The stored origin is N and the native conversion gives exactly this reading. [Tatar–Russian dictionary](https://speak.tatar/tt/dict/tat-rus/gar-iii/) · [Kazan Federal University study, p. 23](https://dspace.kpfu.ru/xmlui/bitstream/handle/net/29950/2015-093.pdf?sequence=-1#page=23)

## Group 66 · Back-vowel Tatar verbal and locative suffixes

Applied in `cfe2387`. Ten stored whole-word reviews supplied 33 g → ğ corrections in 32 sentences. Eight examples of the same situation occur in four locative derivatives in addition to Цехтагы, for nine locative corrections. The 24 verbal corrections include 17 формалаштырганда and three планлаштырганда. Source context provides direct parallels: sent_001832 has both ачылгач and ябылгач, with yabılğaç already in the export; sent_018587 has montajlağannan earlier in the very sentence that gives demontajlagannan. The guide prints yasalğanda (§7), andağı (§80), and başlağaç (§93). The same §93 note also prints paragraflardagı with plain g. The proposals use the regular suffix spelling in these reviewed sentences. [Reference PDF](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>) · [Proposals, holds and controls](../audit/full_scan/group-66-tatar-suffix-g.tsv)

The two марттагы tokens remain with the §40/§65 calendar decision, and январендагыча remains with the January source variants. In sent_018781 the wording арендагы бирүчегә may reflect source damage; the sentence also has арендага (субарендага) бирү. Keep all four pending for consolidated review. The table records the 242 lexical-g comparisons and 56 other comparison tokens, including the previously corrected Group 2 forms.

## Group 67 · Stems with spellings printed in the guide

Applied in `ac677f5`. The corrections cover 58 occurrences in 51 sentences. Each family has a printed example in the guide. The changes preserve capitalization and inflections. [Reference PDF](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>) · [Proposals and comparison contexts](../audit/full_scan/group-67-printed-stems.tsv)

| Source family | Current stem | Proposed stem | Occurrences | Guide |
| --- | --- | --- | ---: | --- |
| камзул | qamzul | kamzul | 4 | §§1, 19 |
| карават | qarawat | karawat | 8 | §41 |
| кораб ‘ship’ | qorab | korab | 17 | §10 |
| якшәмбе | yäqşämbe | yäkşämbe | 27 | §91 |
| мияубикә | miyäwbikä | miyawbikä | 2 | §78 prints Miyawbikä |

Two occurrences of корабыз mean “we make plans” or “we rebuild” in context and keep qorabız. The repeated sound мияу-мияу keeps miaw-miaw as documented in the dataset card. All 58 proposed corrections come from stored word reviews.

## Group 68 · March and August at the suffix boundary

Applied in `f78e850`. The dataset preserves both boundary consonants when a month name takes a Tatar suffix beginning with the same consonant. §40 gives mart(ta) and avgust(ta). The dataset extends the pattern to other endings, including marttan and avgusttan. The two Group 66 holds марттагы now give marttağı, matching both августтагы → avgusttağı occurrences. All 75 reviewed occurrences retain tt. The two suffix g → ğ corrections are the only changes in the export. [Reviewed cases](../audit/full_scan/group-68-calendar-endings.tsv)

## Group 69 · January source variants

Applied in `8b401e8`. Five shorter январендагы occurrences support январендагыча → yanvarendağıça. The 109 other январ- occurrences keep their written stem and endings. The month is identifiable in the date in sent_000941, giving гинварында → ğinwarında under §40. For the shortened source гыйнврыннан in sent_019242, ğinwrınnan applies the Group 3 initial reading and preserves the missing а. That exact shortened spelling is a dataset decision. All 155 Group 3 comparisons retain their approved spellings. [Approved occurrences and comparison contexts](../audit/full_scan/group-69-january-variants.tsv)

## Group 70 · Possessive forms of loans ending in -ей

Applied in `d9bc06f`. In five reviewed families (музей, юбилей, лицей, казначей and лакей), 136 occurrences already used the e reading. The six remaining occurrences of музеен now use muzeyen. The dataset carries the vowel of музее → muzeye through the accusative ending -n. The source explicitly prints музейы in көтепханә-музейы and retains muzeyı there. Two Лакеев surname occurrences were also checked.

The guide’s §80 example krayı concerns край. For музей the choice draws on the released inflections and published Latin usage. Azatlıq prints both muzeye and muzeyın, and the Latin rendering on Speak.Tatar gives muzeyen. The three outstanding Group 49 holds involving other stems are бурзаеннан, котельныена and теорилеен. [Azatlıq on the National Museum](https://www.azatliq.org/a/745918.html) · [Azatlıq on the Därdmänd museum](https://www.azatliq.org/a/743299.html) · [Latin rendering on Speak.Tatar](https://speak.tatar/tt/lit/tat/text/janga-uyilgan-uylar-10/?a=latin) · [Full list and contexts](../audit/full_scan/group-70-possessive-ey.tsv)

## Group 71 · Borrowed names and shortened words taking dative -ка

Applied in `17c5b92`. Section 58 gives frakka, krugka and tankka. The decision extends this loanword rule to the 38 formerly held occurrences with an ordinary borrowed stem ending in k or g followed by written -ка. Section 44 prints Nyu-York, giving Nyu-Yorkka. The same suffix gives Peterburgka, Vladivostokka and Kolçakka. Bryanskka preserves the written -ск under the card’s established place-name convention. Petrburgka and Danitsgka retain the source stem spellings. The one voiced Люксембургга in the passage about Rosa Luxemburg keeps Lyuksemburgğa. Her name also occurs with written -ка, giving Lyuksemburgka.

Group 81 subsequently resolved РОКка → ROKka. A history of the party identifies РОК as Российская организационная комиссия. The 159 previously approved Group 4 datives serve as controls. [Guide, §§44, 58 and 62](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>) · [Historical expansion of РОК](https://djvu.online/file/U8kVZxTKCojlb) · [All 40 decisions and the comparison occurrences](../audit/full_scan/group-71-borrowed-name-datives.tsv)

## Group 72 · Written а in сәгать and сәнгать

Applied in `f208f0f`. The family check yielded 18 corrections in 13 sentences. Eight киловатт-сәгать occurrences now give kilovatt-säğat, while the two joined киловаттсәгать records already have kilovattsäğat. Eight occurrences of сәнгать in compounds, plus the single сәнгатьлелек-художестволылык, now use sänğat-. The remaining change is in 17сәгатькәчә. The targets preserve the printed digits, separators, and endings. The source variants сәгәт and сәгәтләрдә already use ä at the second vowel. The surname СӘНГАТУЛЛИНА and the personal name Хәсәнгата are comparisons. All 18 original flags were reconciled at their source offsets.

Section 44 explicitly prints kilovatt-säğät and §81 prints sänğät. Choosing a throughout the two families follows the dataset’s stated written-vowel convention. Azatlıq also uses säğat for a time of day. [Reference guide](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>) · [Azatlıq time-of-day example](https://www.azatliq.org/a/739910.html) · [Full list and contexts](../audit/full_scan/group-72-written-vowels.tsv)

## Group 73 · Separating ь before я and е

Applied in `3bcd08c`. The 344 approved apostrophe insertions in 301 sentences give spellings such as ателье → atelʼye, варенье → varenʼye, Васильев → Vasilʼyev, Илья → İlʼya and Наталья → Natalʼya. The guide prints talʼyan and konʼyak in §35. The dataset also marks separating ль and нь in the reviewed front-vowel contexts. All 5,454 occurrences screened for ья and ье were verified, including 61 held names and 5,049 comparison occurrences. Four Артаньян occurrences follow §76 and лөньяга retains the native compound boundary. Twenty-four Ольга → Olʼga occurrences and one Ольганы → Olʼganı were checked separately. [Reference guide](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>) · [All spellings and contexts](../audit/full_scan/group-73-separating-soft-sign.tsv)

## Group 74 · §65 at suffix boundaries in borrowed names and printed variants

Applied in `360038e`. §65 illustrates the shared boundary consonant with artist-ta → artista and poyezd-dan → poyezdan. Applying the same treatment to borrowed proper names is a dataset decision. Thirty-two occurrences in thirteen names qualify. Examples include Ташкентта → Taşkenta, Будапешттан → Budapeştan, Фонтейнның → Fonteynıñ and Бернштейннар → Bernşteynar. The existing Коминтернның → Kominternıñ is a comparable genitive. Three further proposals preserve every letter of the printed stem and reduce only the suffix overlap in пуктта → pukta, таксттагы → takstağı and авиатраспортта → aviatrasporta. The five uncertain source spellings эвангарддык, фронттовикларның, объекттларын, аргументт and подпункттны are held for the consolidated review. The table covers the 40 open findings from the overlap screen and 88 comparison occurrences. The month-name exception from Group 68 continues to apply. [Reference guide, §65](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>) · [Proposals, holds and contexts](../audit/full_scan/group-74-suffix-overlap.tsv)

## Group 75 · Softness at suffix boundaries and the printed Kreml stem

Skipped. The dataset keeps the softness mark for written ль in Кремль → Kremlʼ and кремль → kremlʼ, including кремльләре → kremlʼläre. §80 prints Kreml and kreml. The card documents the decision to keep the usual conversion across this family. All 18 proposed edits were declined. The 115 other marked loan boundaries keep their current spellings. All 1,040 listed occurrences were checked against the current export. [Reviewed cases and declined proposals](../audit/full_scan/group-75-soft-sign-boundaries.tsv)

## Group 76 · Foreign names with льо and ньо

Applied in `0fa8ba5`. Five occurrences across four foreign names now extend the Group 5 spelling convention to Михальовце → Mixalʼovtse, Мундиньо → Mundinʼo, Мурильоның → Murilʼonıñ and Шильон → Şilʼon (twice in Tatar titles of Byron’s poem). Three occurrences of Хейньоки → Xeynyoki retain the glide in Finnish Heinjoki. Казаньоргсинтез → Kazanʼorgsintez and Шамильоглу → Şamiloğlu each have о at the start of a separate component. The review reconciles all 94 occurrences of the two written sequences, plus Раяйоки → Rayayoki as a comparison. [Proposals and sentence contexts](../audit/full_scan/group-76-soft-sign-o-names.tsv) · [Finnish place-name evidence](https://kaino.kotus.fi/www/verkkojulkaisut/julk54/Kannaksen_kylat.pdf#page=123) · [Chillon Castle on Byron’s poem](https://www.chillon.ch/en/history-and-collections/)

## Group 77 · Initial Е in borrowed Russian abbreviations

Applied in `d72921f`. The group follows the card’s YE for initial Russian Е, YU for Ю and dotted İ for И across inflections. The approved suffix-free bases are ЕГРЮЛ → YEGRYUL (25 corrections), ЕГРН → YEGRN (18), ЕПГУ → YEPGU (7), ЕГРП → YEGRP (6), ЕДДС → YEDDS (4), ЕСИА → YESİA (2), ЕГИС → YEGİS (1) and ЕДВ → YEDV (1). The three bare ЕСИА examples already have YESİA. In sent_020087, the context describes a health-system appointment record. The ministry names the system ЕГИС ЭЗ РТ. This supports ЕГИС plus the locative -та, with the printed uppercase Т retained in ЕГИСТа → YEGİSTa. The guide’s §§86–89 describe abbreviations generally. The YE/YU mappings here come from the dataset’s Russian-loan convention.

The company name Елазстрой → Yelazstroy (currently Yılazstroy) now shares Yel- with ЕлАЗның and Елазнефтепродукт in the same sentence. All 58 earlier leads (57 abbreviation occurrences and one company) are accounted for. The additional seven proposed corrections affect ЕДВ, ЕДДС and ЕСИАга. Five occurrences remain held for expansion and language review, two written ЕС and three inflected ЕМСД. A parallel passage has literal Latin EMSD. [Cases, base forms and sentence contexts](../audit/full_scan/group-77-initial-e-abbreviations.tsv) · [Health ministry appointment system](https://minzdrav.tatarstan.ru/file/pub/pub_3684137.pdf#page=25) · [Tax service on ЕГРЮЛ and ЕГРИП](https://www.nalog.gov.ru/rn77/service/egrip2/access_order/) · [Елабужский district on ЕДДС](https://pravo.tatarstan.ru/file/npa/2026-03/1808425/npa_1808426.pdf#page=7)

## Group 78 · КФУ in university and multifunctional-centre contexts

Applied in `c1e4cb0`. §86 and the card derive Tatar initials from the expanded words. The Tatar name Казан федераль университеты supplies QFU from Qazan and keeps that stem in cases such as КФУның → QFUnıñ and КФУда → QFUda. Of 103 university occurrences in Tatar contexts, 51 already used QFU and 52 changed from K to Q. In sent_027923 a university professor and a university institute previously had different initials in the same sentence.

Thirty further КФУ occurrences identify multifunctional centres. Күпфункцияле үзәк supplies K from küp. For these printed КФУ spellings the approved form is KFU, preserving У → U. The 98 comparison tokens written КФҮ or КФү already use KFÜ or KFü. The street addresses in sent_022598 and sent_025892 match district records naming multifunctional centres. The verified export contains all 82 approved corrections in 76 sentences. [All 231 occurrences](../audit/full_scan/group-78-kfu-in-context.tsv) · [Kazan Federal University in Tatar](https://ifmk.kpfu.ru/news/kazan-universitetynda-tatar-tele/) · [Tatarstan government on КФҮ](https://mtsz.tatarstan.ru/file/pub/pub_ta_3659462.pdf#page=14)

## Group 79 · Tatar initials across bare and suffixed forms

Applied in `dda7599`. Under §86 the Tatar expanded words supply the initials. In sent_017324 the source defines КИЭП as Кабул итү эвакуация пункты, and the reference uses qabul. The six approved targets use QİEP (including QİEPqa and QİEPnıñ). The eight bare ККК forms in waste collection and disposal passages now use QKQ from каты коммуналь калдыклар, in line with КККны → QKQnı.

For closed joint-stock companies, ябык supplies a single initial Y. Three ЯАҖ tokens now match the existing ЯАҖнә → YACnä. Seven bare ЯАЖ and one ЯАЖнең now use YAJ and YAJneñ, preserving the printed Ж as J. For example, the corpus writes the company Здравмедтех-Поволжье with both abbreviations in sent_006625 and sent_013944. The group has 25 verified corrections in 19 sentences, two consistent forms and 73 comparison forms for ААҖ and ААЖ. [All 100 occurrences](../audit/full_scan/group-79-tatar-abbreviation-stems.tsv)

## Group 80 · Paired Tatar initialisms

Applied in `23a4c4d`. In 15 public-company references, ГАЖ → ĞAJ takes Ğ from гавами and retains J for the printed Ж. Fourteen unabbreviated occurrences of гавами before акционер or акционерлык give ğawami. Nine ГАҖ forms already use ĞAC, including three suffixed references to Камгэсэнергострой, which also occurs with ГАЖ. The republic’s company list confirms the full designation for КАМАЗ. [Official list, entry 125](https://pravo.tatarstan.ru/tat/file/npa/2022-05/985332/npa_ta_985336.pdf#page=12)

In sent_003712, a single land application pairs БККШӘ and ЯККШӘ after discussing бакчачылык and яшелчәчелек. The approved BKQŞÄ takes the shared KQŞÄ from the card’s ЯККШӘ → YKQŞÄ, where the second К stands for карамаган. The common expansion is inferred from this pairing and the card. The group has 16 verified corrections in 16 sentences, ten consistent initialisms and 14 comparisons with the expanded company designation. [All 40 occurrences](../audit/full_scan/group-80-paired-tatar-initialisms.tsv)

## Group 81 · Deferred abbreviation readings

Applied in `21fbd47`. Three Cyrillic company names follow the card’s dotted capital И correspondence, giving TAİF, AVİA and VAMİN. Three of the four uppercase company references already use TAİF. The English form TAIF-NK is also attested. [English and Russian company names](https://data.consilium.europa.eu/doc/document/ST-14462-2026-INIT/en/pdf#page=73)

The Council of Europe reading ЕС → YS in sent_013883 takes one initial from each word of Европа Советы. The ЕС in the Russia–EU session title in sent_024435 remains held because the title leaves the language of the initials uncertain. For the historical party commission РОК, the approved РОКка → ROKka extends the approved §58 loan-final-k treatment to its Russian abbreviation. [Tatar expansion of the Congress title](https://addnt.ru/tt/assembly/chair/) · [Expansion of РОК](https://leninism.su/works/59-tom-21/2604-primechaniya-21.html)

The approved base for printed ЕМСД is YEMSD. The official Russian name starts with единая and has the longer abbreviation ЕМСЭД. The four-letter source form takes initial YE under the same Russian administrative-initialism decision as ЕГИС → YEGİS and ЕГРЮЛ → YEGRYUL. This gives ЕМСДГА → YEMSDĞA and ЕМСДНЫҢ → YEMSDNIÑ in sent_004433, and ЕМСДга → YEMSDğa in sent_017048. The two literal Latin EMSD forms in sent_028358 follow their source spelling. [Official system definition](https://pravo.tatarstan.ru/file/npa/2021-12/902347/npa_902348.pdf#page=3) · [All 16 occurrences and evidence](../audit/full_scan/group-81-deferred-abbreviations.tsv)

## Group 82 · Suffix-free abbreviation inventory

Applied in `489e653`. The collapsed alphabetical appendix contains the 171 checked source and Zamanalif base pairs. They cover 4,438 occurrences in 2,902 released sentences, including the joined spelling ФЗномерлы. All 171 bases agree with the current targets. For 161, the corpus supplies the exact source base as a word or word component. For the other ten, attached endings identify the base, as in ЦОДны → TSODnı and ЭВМнар → EVMnar. The main text illustrates the source-script distinction in FIFA → FIFA and ФИФА → FİFA. [All 171 entries with attested forms](../audit/full_scan/group-82-abbreviation-inventory.tsv) · [Occurrence checks](../audit/full_scan/group-82-abbreviation-occurrences.tsv)

## Group 83 · The kilojoule symbol

Applied in `4932048`. The diet table in sent_002674 writes its energy heading in кДж, previously kDj in the export. In sent_003510 both occurrences of кДж/моль render as kJ/mol through an explicit sentence-export rule. The three tokens represent the same energy unit. The verified export now uses the conventional symbol kJ in the heading as well. The reference guide’s §90 discusses the punctuation of standard measurement abbreviations and gives no kilojoule spelling. NIST explicitly gives kJ for dietary energy. This decision covers кДж as a unit. The table includes Дж in personal initials and Джоуль in Джоуль-Ленц as comparisons. [Proposed change and comparison passages](../audit/full_scan/group-83-kilojoule.tsv) · [Existing chemistry decision](zamanalif_conversion_rules.md) · [NIST, Table 4](https://nvlpubs.nist.gov/nistpubs/Legacy/sp/nistspecialpublication1038.pdf#page=11)

## Group 84 · Lexical readings of я

Applied in `7ba2eb5`. Section 39(a), on page 11 of the reference PDF, prints qiämät, with dotted i and no written glide. The updated database and converter use this stem in 48 occurrences, including Кыямәткә → Qiämätkä and Кыямәттә → Qiämättä. The 24 separate кыям forms, including names and a prayer term, were checked as comparisons. [Reference PDF, §39](<Latin grafikası nigezendä tatar alfavitın torğızu turında.pdf>)

All 12 киная occurrences concern allusion or figurative expression. The Academy entries for ALLUSION and ALLUDE attest kinayä, kinayäle and kinayäläp. The converter and seven word reviews preserve that stem through the written endings, including кинаяне → kinayäne and кинаяләр → kinayälär. The full export differed at precisely the approved 60 tokens. [Aligned dictionary readings](../tests/antat_gold_reference_cases.py#L3217) · [All 84 locations](../audit/full_scan/group-84-lexical-ya.tsv)

## Group 85 · Шәриф Камал and Зыя Камали

Applied in `7045c6c`. In sent_000907 the writer Шәриф Камал appears among authors whose names take a possessive suffix. The previous export rendered him as Şärif Kamalı there. His other 26 corpus occurrences use Q. Azatlıq prints both Şärif Qamal and Şärif Qamalnıñ, while English museum literature uses Sharif Kamal. A contextual review now gives Şärif Qamalı in sent_000907. The reference’s theater example with K identifies Галиәсгар Камал. [Tatar-language nominative and genitive](https://www.azatliq.org/amp/810468.html) · [English museum literature, p. 46](https://comcol.mini.icom.museum/wp-content/uploads/sites/9/2021/01/No36jan21.pdf#page=46)

Four occurrences for the educator Зыя Камали use Qamali, attested for him in Tatar Latin. The reference’s §76 Kamali is part of another name. Group 86 revisits the fourteen remaining holds. [Azatlıq on the educator](https://www.azatliq.org/a/742311.html) · [Review passages](../audit/full_scan/group-85-kamal-names.tsv)

The separate recheck of all 47 person-versus-settlement flags found 29 lexical settlement names ending in -ka, 17 surname datives in -qa and one dative of the city Ростов. All 47 current targets fit. [Passages and decisions](../audit/full_scan/person-settlement-recheck.tsv)

## Group 86 · Remaining Камал occurrences

Applied in `2133780`. Two occurrences identify the Bashkir writer Ринат Камал. In sent_005331 the title Таня-Таңсылу also identifies his novel. A Bashkir-language study uses Ринат Камал and Ринат Камалдың for him. Bashkir Cyrillic distinguishes К (k) and Ҡ (q). The verified export retains the source vowels and Tatar case ending, giving Rinat Kamal in sent_015621 and Rinat Kamalnıñ in sent_005331. Applying this evidence to the surname in a Tatar sentence is an editorial choice. [Ufa university publication, p. 127](https://uust.ru/media/documents/digital-publications/2023/327.pdf#page=127) · [Bashkir romanization table](https://assets.publishing.service.gov.uk/media/5d6f825aed915d08f9a72a4d/TABLE_OF_CORRESPONDENCES__FOR_BASHKIR.pdf) · [National library author entry](https://libmap.bashnl.ru/index.php/periodika?catid=197&id=273&view=article)

The other twelve occurrences retain Q. The context of one-act plays points to Әнәс Камал, Галиәсгар’s son. The two actors sharing the surname in sent_008688 are the playwright’s brothers. For Ильяс Камал, the orchestra attests international use of Ilyas Kamal. For Өмми Камал, Tatar-language sources also record the vowel variant Кәмал. The Cyrillic sources for the three corpus occurrences all use Камал. Other entries include two references to Камал III, the poet Әгъзам Камал, two given names and a street with an unidentified dedicatee. The approved keeps preserve the current reading where bearer-specific evidence is limited. [Writers’ Union biography](https://sptatar.com/kamal-n-s/) · [Tatar Encyclopedia](https://tatarica.org/tat/razdely/kultura/iskusstvo/teatr/personalii/kamallar) · [Orchestra roster](https://www.la-primavera.org/sostav/?lang=en) · [All 14 passages and sources](../audit/full_scan/group-86-remaining-kamal.tsv)

## Group 87 · Consolidated review of held spellings

Applied in `3d4f20a`. The register checks the current word, its full annotation token and its sentence for 196 distinct locations. It contains all 168 held occurrences from the earlier omitted-ё sweep, the remaining ten first-pass ё suggestions, and related decisions about endings, source damage and contracted мәзин. The full export comparison verified 22 approved edits across 18 sentences, 110 keeps and 64 holds. Each hold retains its original reason. [Occurrence register](../audit/full_scan/group-87-consolidated.tsv)

The Кайбыч and Питрәч passages identify Репьёвка and Чёртово. The two Левен occurrences name the Belgian university and its city. For МОЩЕНОЕ, the parallel report lists the same neighbouring settlements around Мощёное. This also resolves the held Russian -ое ending. Березнеговатое retains e in the root and takes -oye. The 22 approved spellings follow only the identified referents. One lexical contrast separates маркерлар for coloured pens from the historic field-marking implement маркёр. In де-Костерның, the cited book identifies Charles de Coster and supports de-Kosternıñ. [Репьёвка](https://tatarica.org/tat/razdely/municipalnye-obrazovaniya/municipalnye-rajony/kajbickij-rajon-1/repyovka) · [Чёртово](https://tatarica.org/tat/razdely/municipalnye-obrazovaniya/municipalnye-rajony/pestrechinskij-rajon-1/chyortovo) · [Parallel place list](https://rkkawwii.ru/history/1943/8/08) · [Agricultural term](https://gramota.ru/biblioteka/spravochniki/slovar-trudnostey/marker-i-marker)

The approved keeps include акушер, маневр and their derivatives where the e reading is attested, and медален where the object awarded or struck is a medal. The six written мәзин forms are contracted. Five suspicious doubles, including аргументт, lack the stem–suffix boundary required by §65. Keeping their targets records the printed source as supplied. Names with insufficient evidence for the particular person or place remain flagged as holds.

## Group 88 · Separating soft signs in names, Киньябулатов and historical hamza

Applied in `d95f031`. All 61 held names from Group 73 and all eight Transoxiana occurrences from Group 57 were checked against the new export. The continuation ннәһер after the folio break is included as one comparison. The register gives 36 verified changes, 14 keeps, one comparison and 19 outstanding holds. The earlier Group 87 holds retain their separate entries. [Full review register](../audit/full_scan/group-88-signs-and-names.tsv)

Twenty-seven changes apply the card’s separating soft sign convention to adapted names. Both the city of Тольятти and Palmiro Togliatti use the stem Tolʼyatti. Azatlıq uses Tol'yatti for the city. Extending it to the person is a project decision based on the common name. The same convention covers Льяшево → Lʼyaşevo and the four Вильямс inflections in the soil-science passages. In the Estonian pair Вильянди and Вильяндимаа the existing stem preserves the glide of Viljandi. A distinct change for Ирек Киньябулатов follows the poet’s published Bashkir form Кинйәбулатов, giving Киньябулатовның → Kinyäbulatovnıñ. [Azatlıq](https://www.azatliq.org/amp/737364.html) · [Estonian place-name guidelines, p. 15](https://unstats.un.org/unsd/geoinfo/UNGEGN/docs/10th-uncsgn-docs/econf/Toponymic_Guidelines_Estonia_2012.pdf#page=15) · [Bashkir edition of the poet’s work](https://kitaptar.bashkort.org/files/Арғымаҡта.%20Шиғырҙар,%20поэмалар.pdf#page=4)

In the eight Transoxiana passages the original Arabic name mā warāʾ al-nahr locates the hamza. The review preserves the adjacent vowel as the Tatar source writes it, giving Мәварәэннәһер → Mäwaräʼennäher and Мавәраәннәһердә → Mawäraʼännäherdä. In the split passage the first fragment becomes Mäwaräʼe and the continuation remains nnäher. The mark and the treatment of the vowels record the agreed dataset convention. [Encyclopaedia Iranica](https://www.iranicaonline.org/articles/mawara-al-nahr/) · [Tatar Writers’ Union on Bigiev’s travel title](https://sptatar.com/bigiev-za-ir/)

## Group 89 · Omitted ё in identified names, places and two lexical forms

Applied in `6cd61f8`. Group 89 revisits all 64 omitted-ё holds from Group 87 and adds 13 related tokens found while checking the Novosheshminsk river and village. Its 77 occurrences comprise 20 changes in 15 sentences, three approved keeps, and 54 holds. Group 88’s 19 held occurrences remain on its separate list. [Full review register](../audit/full_scan/group-89-omitted-yo-followup.tsv)

Fourteen changes concern the river Черемуха, twelve spellings Черемухово and one truncated Черемухо. The river and village are independently documented with ё. The municipal description and archive identify the settlement and its machine-tractor station. The dataset preserves the Tatar sources’ endings and their truncation. [Tatarica on the river](https://tatarica.org/ru/razdely/priroda/gidrograficheskaya-set/reki/cheryomuha) · [Academy toponymic database](https://toponym.antat.ru/toponym/2664) · [District administration](https://novosheshminsk.tatarstan.ru/about/cher.ru) · [State archive guide](https://rgakfd.ru/node/43961)

Five further names refer to the Bugulma inspector Алёна Кучина, the experimental phonetics researcher В. А. Артёмов, the village Приозёрная, the Silesian town Лёвен, and General Шлёмин. In сыек веретенной май, the reviewer retained veretennoy with e. The Tatar verb markyorlaw extends the agricultural reading already approved for markyorlar. The register gives the source for each reading. Two passages citing Андрей Петрович Ковале́вский keep e. Each unresolved occurrence is listed with its context and earlier flag.

## Group 90 · Remaining soft signs in names

Applied in `3b7f4aa`. The register checks the 19 locations carried over from Group 88, with ten verified changes and nine keeps. [Decisions, evidence and contexts](../audit/full_scan/group-90-remaining-soft-sign-names.tsv)

The approved ль readings cover Аргуэльес, Падилья, Ильеус and Вильям. The Spanish and Portuguese names have identifiable originals, and the two people named Вильям appear in separate sources. Their Latin spellings follow the card’s treatment of the Cyrillic adaptation. In Ланья, the Chinese partner university identifies the same person as 李兰宜. KFU gives Ланьи. The spelling Lanʼya marks the final n of the first syllable while retaining the printed я. [Hunan Normal University](https://fscxk.hunnu.edu.cn/shfw/fwzhwhdwcb.htm) · [Kazan Federal University](https://kpfu.ru/imoiv/institut-konfuciya/rukovodstvo)

The five patronymic occurrences have corresponding civil registry entries for Вәкил, Гакыйл and Изил. They retain their current glide. The historical variant Вайян for Édouard Vaillant and the place name Minyar support keeping the current targets in four more occurrences. Two further spellings follow the printed sequences in Евсеньев → Yevsenʼyev and Ельяново → Yelʼyanovo. The discrepancy with the documented institute namesake and the exact Polish settlement remain open source questions. Group 91 brings back the 54 outstanding Group 89 cases.

## Group 91 · Remaining omitted-ё decisions

Applied in `986c723`. The five contextual edits cover Алёна Александровна in the matching newspaper passage, Алексей Алёшин at the KAMAZ signing, the name of the Шахтер farm in two passages and the word слет in a speaker’s thanks to a guest. The latter three readings use lexical context and existing dataset spellings. [All 54 passages with evidence and earlier reasons](../audit/full_scan/group-91-remaining-omitted-yo.tsv)

The 49 approved keeps include Белозерскийда in the historical setting, Березиннар for the orientalist and БЕРЕЗАНКАНЫ for the village near Nizhyn. The 46 other occurrences retain the printed е where the pronunciation remains uncertain.

## Group 92 · ЕС in the Russia–EU plenary title

Applied in `2389235`. In sent_024435, offset 10, ЕС now gives YS in «Россия - ЕС арасындагы үзара мөнәсәбәтләрнең сәяси аспектлары». YS uses the initials of Yevropa Soyuzı. A separate dataset passage (sent_012507) spells out Европа Союзы alongside Россия. The same Tatar expansion appears on page 2 of the KFU newspaper in an account of a visit by the EU ambassador. The panel title itself gives only the initials. [University newspaper](https://kpfu.ru/docs/F636159276/Darelfonyn_09%2012.pdf#page=2)

A check of the full export found one other standalone ЕС. In sent_013883 it denotes Европа Советы, the Council of Europe, and already gives YS under Group 81. [Group 92 register](../audit/full_scan/group-92-european-union-initials.tsv)

## Group 93 · Borrowed к in compounds with акция

Applied in `d49ca8f`. All 348 occurrences starting with акци in the current export were checked, including components after a hyphen. Three previously had q in an акция compound. The release now has фитнес-акцияләр → fitnes-aksiälär in sent_000522 and sent_009253, and онлайн-акциясендә → onlayn-aksiäsendä in sent_012755. Both fitness passages independently print акцияләр earlier in the same list, with the current target aksiälär. The exact inflected form акциясендә also occurs with aksiäsendä in sent_020039. [Occurrences and current spellings](../audit/full_scan/group-93-aktsi-compounds.tsv)

## Group 94 · Borrowed в in surname and patronymic endings

Applied in `825309d`. The group contains 53 occurrences in 34 sentences, covering 30 surnames with Tatar suffixes and 23 Russian-form patronymics. Section 30 prints Ğälimov, Älmievkä and İvanovta. Section 66 gives the surname suffixes -ov/-ova and -ev/-eva. The dataset card also gives Гыйльфанович → Ğıylfanoviç for a patronymic. The approved changes preserve v in these endings, including after the first w in Равилевна → Rawilevna. The release already has Юнысов → Yunısov eleven times and Рахманкуловның → Raxmanqulovnıñ independently of the compound.

Two spellings also restore k. In sent_003746 the same sentence has Пятаковка → Pyatakovqa, supporting Пятаковның → Pyatakovnıñ. In sent_001691 the colonel’s printed surname Сули-ковичның gives Suli-koviçnıñ, retaining the source hyphen. The same sentence has Исакович → İsakoviç. [All 40 spellings](../audit/full_scan/group-94-by-form.tsv) · [53 occurrences](../audit/full_scan/group-94-name-endings.tsv)

## Group 95 · Borrowed stems in compounds

Applied in `225b6cb`. All 40 corrections in 34 sentences are in the export. Six автохуҗалык occurrences now use avto, eleven политорган and three Финорган occurrences use g, and 20 inflected loans retain the softness mark inside a hyphenated token. Examples include орден-медальләр → orden-medalʼlär and тикшерү-контрольдәге → tikşerü-kontrolʼdäge. [Review register](../audit/full_scan/group-95-borrowed-stems-in-compounds.tsv)

## Group 96 · Russian -ние and -нием in cited words and names

Kept the current export at all 47 proposed locations. Section 33 gives compact ie after и. Russian-origin words used as Tatar vocabulary follow that reading. In sent_002000, учреждение хезмәткәрләре gives uçrejdenie xezmätkärläre. A clear Russian quotation can support iye, as in the book title with проявление → proyavleniye. The use of a term in parentheses or an institutional name alone does not establish its reading. The register retains the alternatives discussed and marks them as skipped. [Decision by spelling and context](../audit/full_scan/group-96-by-form.tsv) · [Locations](../audit/full_scan/group-96-quoted-russian-nie.tsv)

## Group 97 · The consonant g in borrowed stems

Group 97 was applied in `d974a00`. Seven SQLite dictionary reviews produced 19 approved changes in 18 of 29,551 export records. All 487 locations were verified. The export manifest matched the backup, migration replay reproduced the stored reviews, a second run applied zero changes, and all 78 training-export tests passed. [Eight spellings](../audit/full_scan/group-97-by-form.tsv) · [Occurrence register](../audit/full_scan/group-97-borrowed-g.tsv)

## Group 98 · Final consolidated review

The approved portion of Group 98 was applied in `f2effc6`. Thirty SQLite reviews reproduce 62 token changes in 52 of 29,551 export records. All 25 дуга forms now use the stem dug-, all four ТТГК occurrences use TTĞQ through inflection, and the joined гомумевропа gives ğomumyevropa. The staged and live exports matched byte for byte, the manifest matched the baseline, and 78 export tests passed. [Applied occurrences](../audit/full_scan/group-98-approved-discussion.tsv) · [Next discussion](../audit/full_scan/group-98-next.md) · [92 outstanding high-confidence occurrences](../audit/full_scan/group-98-outstanding-high.tsv)

Group 98 is complete in `c205c46`. The last nine SQLite reviews produced the ten approved spelling changes in eight sentences. All 29,551 export records, the manifest and all 92 locations in the final spelling discussion were verified. The suite ran 558 tests with four skips. The card now lists the ten approved bases inferred from suffixed forms and the attested КМР → QMR. The backup is in `data/audit-backups/before-group-98-final-families/`. The final abbreviation entries were approved and applied to the dataset card in `154803c`. [Final abbreviation decisions](../audit/full_scan/final-card-discussion.md)

The remaining approved Group 98 readings were applied in `4129ad5` and `903f8a0`. Across 29,551 export records, exactly 106 tokens in 98 sentences changed. These comprise 92 high-confidence occurrences, five гамь readings, both approved abbreviations and seven Tatar place-name occurrences. All 143 decision and comparison locations were verified. Two Tatar addresses give Багряж авылы → Bağryaj awılı. Three comparisons in a Russian heading, address and quoted school name retain g. The card adds 305 bare pairs verified against the export. Ten bases inferred from suffixed forms and КМР remain for discussion. [Applied locations and keeps](../audit/full_scan/group-98-final-approved.tsv) · [Next discussion](../audit/full_scan/group-98-last.md) · [Inventory status](../audit/full_scan/group-98-inventory-disposition.tsv)

## Soft sign before о in льо and ньо

Use `льо → lʼo` and `ньо → nʼo` regardless of the preceding vowel. The dataset uses the modifier-letter apostrophe `ʼ` (U+02BC) and leaves the glide implicit in these two sequences. Expected examples are `батальон → batalʼon`, `павильон → pavilʼon`, `почтальон → poçtalʼon`, `гильотинада → gilʼotinada` and `компаньоны → kompanʼonı`.

Group 5 approved 84 occurrences in 74 sentences across the five loanword families above. Group 76 subsequently resolved the eight foreign-name occurrences and two compound boundaries. [Group 5 occurrences](../audit/full_scan/group-5-soft-sign-o.tsv)

## Overlooked hamza

During the full scan, look for additional words that need a hamza mark (`ʼ`, U+02BC) under §35 and the card’s hamza policy. Search in both directions. Compare corpus vocabulary with hamza-bearing entries found in Tatar dictionaries, pronunciation guides and historical texts, and investigate unfamiliar corpus forms through those sources. Include names, titles, quotations, inflections and compound components. Search spellings with `э`, `ь`, `ъ` and adjacent vowels, as well as words with no visible marker. Check for missing marks within known families alongside newly identified stems.

Verify the meaning and the position of the sound for each candidate. The same spelling can represent the Quran or the color brown (`көрән`). Use the original Arabic where relevant, distinguishing hamza from ʿayn and accounting for the attested Tatar form. At scan-results review, group occurrences by stem and reading, give sentence IDs and context, show current and proposed targets, and cite the source and page or entry supporting each proposal. Identify candidates whose evidence remains inconclusive.

## Incorrect origin readings that affect conversion

During the full scan, flag words and names whose Latin spelling appears to follow the wrong origin reading in context. The reported example is the Tatar given name `Ильшат`: the expected target is `İlşat`. Locate any target that inserts an apostrophe after `l`, checking both `'` and `ʼ`. The non-separating `ь` is omitted here, including when the name occurs in Russian prose.

Compare the same name or stem across spelling variants, inflections and compounds. Include ordinary words where origin changes a consonant or glide, such as `к → k/q`, `г → g/ğ` or `в → v/w`. Use the meaning or identity in the sentence and an attested spelling where necessary. Check the stored origin annotation and the review that supplied the exported target, including inherited family spellings and occurrence-specific decisions.

For each flag, bring the sentence ID, source, current and proposed targets, and the evidence for the intended reading. Record whether the stored origin caused the mismatch, a spelling review overrode a suitable origin, or the cause is unresolved.

## Names and places in Group 9

Group 9 approved 37 occurrences across eight name families in 32 sentences. The four mentions of Елаур name the Nurlat settlement. The ethnonym `даниялеләрне` in sent_005605 retains its existing reading. [Group 9 occurrences](../audit/full_scan/group-9-names.tsv)

## Голль

Use `Голль → Gollʼ` with both stem consonants and the modifier-letter apostrophe for final `ь`. During the full scan, flag the bare surname and its inflections, including `Голльга → Gollʼğa`. Bring each occurrence to review and update the card’s current `Голль → Goll` example when the corrections are applied.

## Эйзенхауэр

Use `Эйзенхауэр → Eyzenxauer`. Preserve source capitalization and carry the stem through Tatar endings, as in `Эйзенхауэрның → Eyzenxauernıñ`. This spelling follows the Cyrillic form by analogy with the foreign surnames in §76, note 4. During the full scan, flag all occurrences for review and update the card’s current `Эйзенхауэр → Eisenhower` example when the corrections are applied.

## Shared stem in Бьярмия and Бьярмланд

Use `Бьярмия → Byarmiä` and `Бьярмланд → Byarmland`. Both names share `Byarm-`, with the usual Tatar-context ending `-iä` for `-ия` and `-land` for written `-ланд`. During the full scan, flag both names and their inflections for review. The agreed targets include `Бьярмияне → Byarmiäne` and `Бьярмиянеке → Byarmiäneke`. Update the card’s examples when the reviewed corrections are applied.

## Яушев

Use `Яушев → Yauşev` throughout the surname family. Preserve the written vowel in `Яу-` and the ending in each occurrence, as in `Яушевлар → Yauşevlar`, `Яушевләр → Yauşevlär` and `Яушевларның → Yauşevlarnıñ`. During the full scan, flag the surname and its inflections for review. Update the card’s `Yawşevlar` example when the corrections are applied.

## Даниял and Данияр

Use `Даниял → Daniäl` and `Данияр → Daniar`. These compact spellings omit the glide after `i` and preserve each name’s reviewed vowel. During the full scan, flag occurrences of both personal names, including inflected and uppercase forms (`ДАНИЯР → DANİAR`). Distinguish the name `Даниял` from forms such as `даниялеләрне` referring to Danes. Bring the current and expected spellings to review and update the card’s examples when the corrections are applied.

## Елаур in Nurlat district

Use `Елаур → Yelaur` for the Nurlat settlement when the source prints `Елаур`. The current export uses `Yılaur` four times across two records. Flag each occurrence for scan-results review and update the card’s example when the corrections are applied. The decision covers the source spelling `Елаур`. [Published Latin spelling in the Nurlatsky District entry](https://en.wikipedia.org/wiki/Nurlatsky_District%2C_Republic_of_Tatarstan)

## Abbreviation inventory for the dataset card

During the full scan, collect every distinct abbreviation in the released pairs, including those seen only with endings. Include mixed-case, dotted, spaced and slash-separated forms. Recover the unsuffixed source and target from context, including uppercase endings such as `-ГА` in `ФДКУГА`. Preserve letters, capitalization and punctuation belonging to the abbreviation itself.

At scan-results review, reconcile readings across occurrences and flag uncertain boundaries or conflicting targets with their sentence IDs. Publish the reviewed inventory in the card’s “Abbreviations, units, and symbols” section as alphabetized source → Zamanalif base pairs. Group inflections into one entry (for example, `КДУ → QDU` covers `КДУның`). Retain each verified reading when one base has multiple targets, as in `КАИ → QAİ` and `КАИ → KAİ`.

Group 8 approved 42 occurrences in 36 sentences across the five bases recorded in the dataset card. The same passage also has a compound-name lead outside this group. In sent_007388, `Елазстрой → Yılazstroy` occurs alongside `Елазнефтепродукт → Yelaznefteprodukt` and `ЕлАЗның`. Check the first company name for initial `Yel-` when reviewing compounds. [Group 8 occurrences](../audit/full_scan/group-8-abbreviations.tsv)

For Cyrillic `ЮНЕСКО`, use the explicit §88 base `YuNESKO`. Flag `ЮНЕСКОның → UNESCOnıñ` for review as `ЮНЕСКОның → YuNESKOnıñ`. Add the bare pair `ЮНЕСКО → YuNESKO` to the inventory. This decision covers conversion from Cyrillic.

Use the PDF’s explicit base spellings for the corresponding names, including §88’s `ЮХИДИ → YuXİDİ` and `КДУ → QDU`. For unlisted abbreviations, derive the represented components from the expansion in context under §86.

For `ЕлАЗ`, use `YelAZ`. Section 89 gives `AlAZ` from the Tatar expansion `Alabuğa avtomobil zavodı`. The dataset preserves the source’s `Ел-` as `Yel-` and the uppercase `АЗ` as `AZ`. Flag the current `ElAZ` for correction at scan-results review.

Preserve the suffix vowel written in the Cyrillic source, including front-vowel endings on initialisms such as `ҮЯВдә → ÜYVdä`. Document this departure from §67 when updating the card.

For Russian administrative abbreviations borrowed intact, use `YE` for initial `Е` when it has the glide, and dotted `İ` for uppercase `И`. Record `ЕГИССО → YEGİSSO` and `ЕГРИП → YEGRİP` as agreed bases, including in suffixed forms such as `ЕГРИПка → YEGRİPqa`. Group 77 resolved the health-system occurrence `ТР ЭСС ЕГИСТа` as `ЕГИС` plus locative `-та` with the printed capital `Т`. The inventory includes `ЕГИС → YEGİS`. These mappings are dataset decisions derived from the Russian reading.

## Hypothesis 1 — Separating ь before я and е in loanwords

Test four mappings for separating `ь` in loans and borrowed names: `лья → lʼya`, `нья → nʼya`, `лье → lʼye`, and `нье → nʼye`. After other consonants, use the glide alone for separating `ья` and `ье`. The trigger is the local sequence. Preserve ordinary softness in `Харьков → Xarʼkov` and `секретарь → sekretarʼ`, hamza readings, and the agreed `льо → lʼo` and `ньо → nʼo`.

During the requested scan, compare current and candidate targets by stem and occurrence. Include `ателье`, `варенье`, and the name `Илья` as cases that gain an apostrophe. Check agreement with §35’s `talʼyan` and `konʼyak`, and report explicit PDF differences such as `статья` (law text `statʼya`, candidate `statya`). Bring the results to review before adopting the hypothesis.

## е and я — front and back vowel readings

During the full scan, check Cyrillic `е` for both substitutions (`ye` where `yı` is expected and `yı` where `ye` is expected). Check `я` for both `ya` in place of `yä` and `yä` in place of `ya`. Compare each occurrence with §33, the card’s lexical examples and the same stem in comparable contexts, including inflections and compound components. Inspect consistently repeated readings as well as variation within a family.

Use `егет → yeget` and `ел → yıl` as checks for `е`, and `идеяләр → ideyalär` and `ямьсез → yämsez` for `я`. Account for the stem, suffix and language of the passage. An ending by itself does not settle the stem vowel. Respect independently supported readings such as plain `e`, an undotted Russian `ё`, or compact `ия → iä`. Bring each suspected mismatch to review with the sentence ID, source word, current and proposed targets, and supporting evidence.

## Full-scan results

The released dataset was scanned on 8 December 2026. The [full report](../audit/full_scan/README.md) links the decisions above to word forms, individual occurrences, external lexical evidence and the provisional abbreviation inventory. The dataset and card await results review. [Resume instructions](../audit/full_scan/resume.md)

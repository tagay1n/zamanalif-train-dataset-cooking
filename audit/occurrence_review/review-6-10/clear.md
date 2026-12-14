# High-confidence corrections for batches 6–10

[Review order](README.md) · [Five-batch summary](../batches-6-10.md)

The row and word links open the original findings, including contexts in both scripts and evidence. A blank proposal is shown as an em dash. The current column refers to the original batch 10 baseline. See the [verified release](C01-C18-release.json) for the applied changes. C01–C18 are resolved. Of the 263 high-confidence findings, 260 were applied and three were retained.

<a id="c01"></a>

## C01 · Dative -qa on names and a term for a person

**Applied in SQLite** for 5 ledger occurrences and the supplemental occurrence at row 17,412. [Record of all six changes](C01-applied.json).

The three surnames ending in v take the Tatar dative, as in [Козинцевка and Грызловка](../../../DATASET_CARD.md#L309). The [rule for loans](../../../DATASET_CARD.md#L102) also supports -qa after p and b in the other two examples. All five changes replace only the k of the suffix, preserving capitalization. The [recipient’s name](https://www.nrf.ac.za/about-us/nrf-awards/2023-2/2023-a-rated-researchers-1st-rating/professor-koop-lammertsma/) identifies Куп as the professor’s given name. Keep the printed vowel. At rows 1,067, 3,619 and 5,158 the village name Купка keeps Kupka.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5224 · 23](../batch-6/findings.tsv#L34) | sent_005526 | `Железновка` | `Jeleznovka` | `Jeleznovqa` | биргән заявлениесен хәтерләп, үзенә рекомендация бирүче Андрейкин белән Железновка күз төшерде һәм кызулыктан кипкән иреннәрен еш-еш тибрәткәләп, командиры<br>The soldier looks at Андрейкин and Железнов, two recommenders. This is a dative after surname-final v, unlike a place ending in -овка. |
| [7128 · 26](../batch-8/findings.tsv#L17) | sent_007454 | `Третьяковка` | `Tretyakovka` | `Tretyakovqa` | челек совхозлары наркомы иптәш Кривошеинга һәм Сәламәтлек Саклау наркомы Третьяковка бу наркоматларның эшендә булган һәм сессиядә ачылган кимчелекләрне иң кы<br>The health commissar is the recipient of the warning, parallel to Колдановка and Кривошеинга. Keep Tretyakov as in 394 and add the Tatar dative qa after v. Compare Рожковка in [the earlier C01](../review-1-5/clear.md#c01). |
| [7553 · 30](../batch-8/findings.tsv#L71) | sent_007888 | `Купка` | `Kupka` | `Kupqa` | » исемен Амстердам шәһәре университеты (Нидерланд) профессоры Ламмертсма Купка бирергә.<br>The award recipient is Koop Lammertsma. бирергә takes the dative after final p, unlike the village Купка at rows 1067, 3619 and 5158. |
| [7715 · 20](../batch-8/findings.tsv#L87) | sent_008053 | `МЕРЕЦКОВКА` | `MERETSKOVKA` | `MERETSKOVQA` | 1 нче Ерак Көнчыгыш фронты гаскәрләре командующие Советлар Союзы Маршалы МЕРЕЦКОВКА 2 нче Ерак Көнчыгыш фронты гаскәрләре командующие армия генералы ПУРКАЕВ<br>The heading addresses Marshal Мерецков (stem at 2809). After v the dative is QA as in ПУРКАЕВКА in the next line. Row 17,412 repeats the same address. |
| [7828 · 35](../batch-8/findings.tsv#L103) | sent_008167 | `швабка` | `şvabka` | `şvabqa` | үбәсенә күтәрергә боерам, — диде Газетдин кранчы кыяфәтендәге озын буйлы швабка.<br>The tall Swabian is the addressee of диде, so ка is a Tatar dative following b. Keep v in the loan and apply -qa. |

**Supplemental occurrence for the same decision.** [Row 17,412 · word 18](../../../data/training.jsonl#L17412), `sent_017828`, repeats the same two lines addressing Мерецков and Пуркаев. The second already gives `PURKAYEVQA`. The approved change for `МЕРЕЦКОВКА` from `MERETSKOVKA` to `MERETSKOVQA` was applied here too. This comparison checks the individual occurrence only.


<a id="c02"></a>

## C02 · Comparatives, verb endings and consonant reduction

**Applied in SQLite** for 11 ledger occurrences and 16 supplemental occurrences. [Application record](C02-applied.json). [All 32 occurrences of these six forms](C02-comparison.tsv) include 5 already correct. The 16 supplemental changes comprise 14 further comparatives активрак and the same locative асфальтта at rows 3,627 and 11,810. The first was missed in the earlier scan.

Keep the borrowed stem and use q in the back-vowel suffixes -raq, -qan and -çaq. Compare [the earlier decisions](../review-1-5/clear.md#c02) for активрак and терминлашкан. In асфальтта and инсульттан the consonant cluster ends with the same t that begins the suffix. Keep the softness of l and write one t as in вольтта → volʼta under [§65](../../../DATASET_CARD.md#L97).

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5610 · 28](../batch-6/findings.tsv#L72) | sent_005915 | `активрак` | `aktivrak` | `aktivraq` | оралсызлану өчен, атом коралын сынауны туктату һәм аны тыю өчен тагын да активрак һәм ныграк көрәшсәләр, кешелек дөньясын сугыш фаҗигаларыннан коткарырга |
| [6363 · 13](../batch-7/findings.tsv#L43) | sent_006676 | `асфальтта` | `asfalʼtta` | `asfalʼta` | сәтү буенча район чаралары үткәрү: "Светофорик», «Куркынычсыз тәгәрмәч», асфальтта рәсем конкурсы, «Юл билгесе», «Балалар карашында өлкән җәяүлеләр», үсмер |
| [7612 · 8](../batch-8/findings.tsv#L74) | sent_007947 | `активлашкан` | `aktivlaşkan` | `aktivlaşqan` | Аңлатма язуы 1990 Елларда советлар союзы таркалганнан соң активлашкан, милли үзаң уяну белән бәйле – телләрне саклау һәм үстерү, үзтәңгәллек, |
| [7799 · 31](../batch-8/findings.tsv#L101) | sent_008138 | `асфальтта` | `asfalʼtta` | `asfalʼta` | еклама конструкцияләрендә һәм тышкы мәгълүмат чараларында, агачларда һәм асфальтта язулар һәм сурәтләр ясау рөхсәт ителми. |
| [7840 · 26](../batch-8/findings.tsv#L104) | sent_008179 | `активрак` | `aktivrak` | `aktivraq` | елар һәм мәктәпләр өчен кадрлар хәзерләүче уку йортларына укучылар алуда активрак катнашырга, мастерларның һәм тәрбиячеләрнең идея ягыннан хәзерлеген һәм |
| [8038 · 29](../batch-9/findings.tsv#L6) | sent_008381 | `активрак` | `aktivrak` | `aktivraq` | агы уңай алымнар турында районыбызның белгечләре, экономистлары газетада активрак катнашсыннар иде. |
| [8495 · 12](../batch-9/findings.tsv#L56) | sent_008842 | `активрак` | `aktivrak` | `aktivraq` | змәткәрләрен, аларның семья членнарын җәмәгать производствосына тагын да активрак тарту максаты белән, барлык совхозларда балалар бакчалары һәм яслеләре, |
| [9001 · 14](../batch-10/findings.tsv#L2) | sent_009351 | `активлаштырачак` | `aktivlaştıraçak` | `aktivlaştıraçaq` | дәүләт статистикасы бүлеге белгечләре балалар аудиториясе белән эшләүне активлаштырачак: викториналар, конкурслар үткәреләчәк, тематик стендлар әзерләнәчәк, дип |
| [9010 · 11](../batch-10/findings.tsv#L5) | sent_009360 | `активрак` | `aktivrak` | `aktivraq` | Биектау туган якны өйрәнү музее эшчәнлеге район музейларына агын да активрак рәвештә яшьләрне, мәктәп укучыларын, район халкын җәлеп итүгә булышлык и |
| [9295 · 21](../batch-10/findings.tsv#L44) | sent_009650 | `инсульттан` | `insulʼttan` | `insulʼtan` | яңадан васкуляризацияләүгә медицина күрсәткечләрен билгеләү максатында, инсульттан соң 30 көн узгач тикшереп бетерүгә «Регионара клиника-диагностика үзәге» |
| [9804 · 46](../batch-10/findings.tsv#L102) | sent_010166 | `терминлашкан` | `terminlaşkan` | `terminlaşqan` | челек телләрдә сателлит, сателлоид сүзләре яки шуларның калька-тәрҗемәсе терминлашкан. |

<a id="c03"></a>

## C03 · Detached endings and the genitive of власть

**Applied in SQLite** for 14 ledger occurrences and 24 supplemental occurrences in 34 pairs. [Complete list with context](C03-comparison.tsv) · [Application record](C03-applied.json).

The [detached ending decision](../../../DATASET_CARD.md#L986) applies to quoted terms and numerals. In 9,400 both travel titles take e. In 11,702 four spaced grammar examples require final e after t. Keep all existing spaces and punctuation. The locative at 3,947 follows the same pattern as 6,463 and was missed during the first review. For властенең, compare [row 2,058](../review-1-5/clear.md#c02).

Only these 38 positions changed in C03. The list labels at 8,461 and 8,688 belong to C16, with a parallel at 27,967. Row 8,434 remains a source question. Standalone letters in discussions of multiple sound values, clipped sentence beginnings and the title Таван ен require separate context. The Russian decade marker in 90-е at 7,982 keeps ye. Supplemental comparisons do not extend sentence coverage.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5600 · 4](../batch-6/findings.tsv#L68) | sent_005905 | `е` | `yı` | `e` | О – ы, ө – е сузыкларының язылышына бәйле сүзлек диктантына мондый сүзләр өстәргә мөм |
| [5643 · 50](../batch-6/findings.tsv#L74) | sent_005948 | `е` | `yı` | `e` | нда килсә «э» хәрефе (эш, эт, эри, энә), сүз уртасында һәм сүз ахырыңда «е» хәрефе белән (эше, тешсез, кеше) бирелә. |
| [5910 · 39](../batch-6/findings.tsv#L103) | sent_006217 | `властенең` | `vlastenıñ` | `vlasteneñ` | изүенә каршы халыкара эшчеләр восстаниесе тулысынча җиңгәнгә кадәр Совет властенең шул юлдан барачагына үзенең бик нык ышанганлыгын белдерә. |
| [6463 · 7](../batch-7/findings.tsv#L53) | sent_006778 | `ендә` | `yendä` | `endä` | Шуннан бирле алар язучының «Сайланма әсәрләр»ендә һәм төрле җыентыкларда басылып киләләр, кайберләре үзләре генә аерым бер |
| [6598 · 17](../batch-7/findings.tsv#L66) | sent_006916 | `властенең` | `vlastenıñ` | `vlasteneñ` | литетның, чиновникларның совет властенә буйсыну-дан баш тартулары, совет властенең таләпләрен һәм бойрыкларын үтәмәүләре бәреп төшерелгән эксплоататор сыйн |
| [7752 · 6](../batch-8/findings.tsv#L95) | sent_008091 | `ен` | `yın` | `en` | Кайтым юнәлеше фигыль нигезенә -ын/-ен, -н кушымчалары ялганып ясала: *бәзәнү, өтүнү, силкинү, тартыну, йуыну, |
| [7767 · 17](../batch-8/findings.tsv#L97) | sent_008106 | `е` | `yı` | `e` | л-Коръән» (Казан, 1910), Габдулла Мөхәммәдфәезнең «Мохтәсар гыйльме халь»е (Казан, 1908), «Шөрут әс-салят» (Казан, 1911), Һ. Максудиның «Тәһарәт (Г |
| [8034 · 10](../batch-9/findings.tsv#L5) | sent_008377 | `ен` | `yın` | `en` | әлән, Ә.Еники үзенең истәлекләрендә Галимҗан Ибраһимовның «Безнең көннәр»ен бик яратып укыганлыгын әйтә: «Сары кәгазь тышлы, соры кәгазьгә басылган, |
| [8296 · 9](../batch-9/findings.tsv#L34) | sent_008643 | `е` | `yı` | `e` | ловның гарәп телендәге «Тәбсыйрат әл-мөршидин мин әл-мәшаих әл-халидийин»е («Халидия [тармагы] шәехләре остазларыннан кулланма»сы) нәкышбәндия тари |
| [9066 · 9](../batch-10/findings.tsv#L11) | sent_009416 | `е` | `yı` | `e` | Төп мәсьәләгә керешкәнче, гомуммәгълүм булса да, архив «эш»е исемендәге «башкорт» атамасының бу очракта фәкать сословиене белдергәнле |
| [9154 · 43](../batch-10/findings.tsv#L25) | sent_009507 | `ерлек` | `yerlek` | `erlek` | Әдәби телдәге билгесез үткән заман кушымчасы -ган, -гән урынына -ырлык, -ерлек кулланыла: *Анда барырлык түгел (Анда бара торган түгел ). |
| [9400 · 16](../batch-10/findings.tsv#L55) | sent_009756 | `е` | `yı` | `e` | ләренә сәяхәтнамәсе, Заһир Бигиевнең (1870–1902) «Мәвараэннәһердә сәяхәт»е, ХХ йөз башында Фатыйх Кәриминең (1870–1937) «Кырымга сәяхәт» һәм «Европ |
| [9400 · 32](../batch-10/findings.tsv#L56) | sent_009756 | `е` | `yı` | `e` | хәтнамәсе» хезмәтләре, Садретдин Максудиның (1878–1957) «Англиягә сәяхәт»е һәм башкалар билгеле. |
| [9525 · 35](../batch-10/findings.tsv#L68) | sent_009884 | `е` | `yı` | `e` | елдә дә охшаш, ләкин һәр телнең үзенә хас үзенчәлекләре ([а], [ы], [о], [е], [и] авазлары һәм сузыклар редукциясе); в) татар теленең үзенә генә хас |

<a id="c04"></a>

## C04 · Young people and years in compounds

**Applied in SQLite** for 12 ledger occurrences and 24 supplemental occurrences across 32 pairs. [The comparison table](C04-comparison.tsv) lists all 36 replacements and five already-correct examples. [Application record](C04-applied.json).

- §2 explicitly gives `yäş`. It applies to young livestock, people and institutions, the two newspaper titles at 15,734, and age in `илле яш тулуы` at 19,703. Keep case and the original Cyrillic. The names Яшка at 1,114 and Яшевка at 21,849 are separate words.
- §33(4) gives `ел → yıl`. In the compounds the second part is `yıllıq`. Compare the [earlier сигезъеллык decision](../review-1-5/clear.md#c05), меңьеллык at 6,264 and both instances of өчьеллык in 14,106. Row 15,123 lacks a separator in `күпеллык тәҗрибәбез`. The meaning is still many years of experience, so the approved Latin spelling is `küpyıllıq`.

Supplemental occurrences are comparison checks only and leave sentence coverage unchanged.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5758 · 23](../batch-6/findings.tsv#L85) | sent_006064 | `яш` | `yaş` | `yäş` | омитеты илнен колхозларындагы һәм совхозларындагы барлык пионерларга һәм яш терлекләрне тәрбияләп үстерү һәм карау турында мәктәпләрдә һәм пионер ое |
| [6030 · 20](../batch-7/findings.tsv#L4) | sent_006339 | `яш` | `yaş` | `yäş` | тыннар турында; туктаусыз өйләнүдән һәм аерылышудан башканы белми торган яш кешеләр турында; акча, дачалар, дан күзәтеп йөреп бер ирдән икенчесенә к |
| [7208 · 4](../batch-8/findings.tsv#L31) | sent_007534 | `меңъеллык` | `meñyellıq` | `meñyıllıq` | «Япония курчаклары» күргәзмәсенең меңъеллык Казанга килүе Татарстанның дөнья мәдәнияте үсешенә керткән өлешен бәяләү |
| [7332 · 8](../batch-8/findings.tsv#L42) | sent_007662 | `яш` | `yaş` | `yäş` | СССР Жир Эшләре Халык Комиссариаты, Кесовогор пионерларының яш терлекләр өстеннән шефлык итү буенча пионерларның һәм мәктәп балаларының |
| [8221 · 35](../batch-9/findings.tsv#L17) | sent_008568 | `Яш` | `Yaş` | `Yäş` | рәвештә яңадан эшләп, дөньяга бердән-бер фәнни карашны, куәтле, мәңгелек Яш карашны — диалектик материализмны тудырдылар. |
| [8627 · 22](../batch-9/findings.tsv#L71) | sent_008975 | `меңъеллык` | `meñyellıq` | `meñyıllıq` | рләренең урыннары, дин өчен шәһит киткән сәед һәм шәехләрнең астаналары, меңъеллык кулъязмалар һәм нәсел шәҗәрәләре белән язып-беркете-леп калдырылган, мәң |
| [9143 · 21](../batch-10/findings.tsv#L23) | sent_009496 | `яш` | `yaş` | `yäş` | ар: „Без бөтен дөньяның эшче һәм крестьян яшләре белән берлектә, алдынгы яш интеллигенция белән, КИМ белән берлектә, яшләрнең социалистик интернацио |
| [9143 · 35](../batch-10/findings.tsv#L24) | sent_009496 | `яш` | `yaş` | `yäş` | листик интернационалының хыянәтчел җитәкчеләре артыннан барудан туктаган яш социалистлар белән берлектә, империалистик сугышка һәм аны тудырган сәбә |
| [9336 · 8](../batch-10/findings.tsv#L48) | sent_009692 | `яш` | `yaş` | `yäş` | Социалистик ярышка катнашучы колхоз һәм совхоз комсомолецлары, яш колхозчылар, совхозларның һәм МТС ларның яш эшчеләре, тунга сөрүдә стаха |
| [9336 · 14](../batch-10/findings.tsv#L49) | sent_009692 | `яш` | `yaş` | `yäş` | з һәм совхоз комсомолецлары, яш колхозчылар, совхозларның һәм МТС ларның яш эшчеләре, тунга сөрүдә стахановчы эш үрнәкләре күрсәтегез, дәүләткә ашлы |
| [9355 · 23](../batch-10/findings.tsv#L50) | sent_009711 | `яш` | `yaş` | `yäş` | һәренең бу предприятиеләр урнашкан Сталин һәм Таганка райкомнарын һәрбер яш эшчегә хезмәткәргә СССР Верховный Советы Президиумы указын һәм ВЦСПС мөр |
| [9774 · 27](../batch-10/findings.tsv#L98) | sent_010136 | `меңъеллык` | `meñyellıq` | `meñyıllıq` | знең тамырлар — Бизнәдә!» китабы тулаем төбәк тарихын да, Бизнә авылының меңъеллык үткәнен дә тирәнгәрәк төшеп, бик күп тарихи документларга нигезләнеп, тө |

<a id="c05"></a>

## C05 · Vowels in stems, possessives and dates

**Applied in SQLite** for 14 ledger corrections and eight additional occurrences across 19 pairs, including both given names marked for judgment in the original comparison. [All 22 changes with context](C05-comparison.tsv) · [Application record](C05-applied.json). Comparison checks do not advance sentence coverage.

- Use yäki for the conjunction in the two joined forms at 5,135 and 19,630. Preserve the joins. At 7,652 the discretionary breaks in each бу­ен­ча disappear in the target. Read all three as buyınça as in PDF §60 and the adjacent pension passages. The [card](../../../DATASET_CARD.md#L985) documents reading through the breaks.
- In the three election notices a genitive names the candidate. A single representative follows the dash, Хәбибуллин at 7,301, Гыйззәтуллин at 14,726 and Габдрахманов at 23,100. Use doverennıyı like [the Tatar possessive вожатые](../../../DATASET_CARD.md#L145). Preserve the distinction between подпольедә at 7,990 and 20,246 and подпольеда at 960.
- The [historical ля decision](../../../DATASET_CARD.md#L207) applies to Дәхлян, both examples of мөбтәля and both nouns in the title at 7,790. The evidence column documents the readings. PDF §31 supports Xawa in the name of Eve. The calendar passages follow §40 and [the approved июльго at 1,150](../review-1-5/judgment.md#L787), retaining printed vowels outside the specific correction.
- For the surname at 7,216 and 10,339 use [the approved Äwxädiev at 104](../review-1-5/clear.md#c14). [Erik’s account](https://kazan-journal.ru/news/kazan-i-kazantsyi/godyi-velikoy-otechestvennoy-v-kazani) connects his father to the music school. Separately, at 11,767 and 21,866, Розалия Әүхәди кызы contains her father’s given name. [The name dictionary](https://www.tatar.kz/tatar_imena.pdf#page=45) documents the form Әүхәди. The approved Äwxädi extends the §31 analogy to this stem. The evidence does not settle the family’s pronunciation.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5135 · 39](../batch-6/findings.tsv#L17) | sent_005435 | `тапшыруяки` | `tapşıruyaki` | `tapşıruyäki` | ипаль районыуставында бигеләнгән тәртиптә, шулай ук имза куйдырып шәхсән тапшыруяки почта элемтәсе аша юллау юлы белән җиткерелә. |
| [5176 · 35](../batch-6/findings.tsv#L24) | sent_005477 | `Адәм-Хава` | `Adäm-Xava` | `Adäm-Xawa` | ормышын мәүзуг вә мөндәриҗә итеп ала башлаган булса, икенче яктан, аның «Адәм-Хава» турындагы легендаларны «гыйсъян» юлында хәрәкәтләндереп куюы да күренде |
| [5392 · 1](../batch-6/findings.tsv#L50) | sent_005696 | `Дәхлян` | `Däxlyän` | `Däxlän` | Дәхлян, ихтимал ки, үзе бөек һәм галим адәмдер, әмма хакыйкый һәм хөкем чыгаруч |
| [5656 · 34](../batch-6/findings.tsv#L75) | sent_005961 | `мөбтәля` | `möbtälyä` | `möbtälä` | актыр, тагы ачлыкның нәтиҗәсе булган башлыча яшелчә цинга, тифлар берлән мөбтәля булып, әллә никадәр кешеләр вакытсыз каберләргә керәчәктер. |
| [6731 · 4](../batch-7/findings.tsv#L82) | sent_007052 | `июльго` | `iyülgo` | `iyülğo` | Алар ремонт эшләрен 20 июльго, һәр өч мәктәпне ягулык материалы белән тәэмин итәргө, Кызыл Тау җидеелл |
| [7216 · 2](../batch-8/findings.tsv#L33) | sent_007543 | `Әүхәдиев` | `Äüxädiev` | `Äwxädiev` | Ильяс Әүхәдиев исемендәге музыка көллиятеннән Раил Габдрахманов, Минзәлә педагогика көл |
| [7301 · 20](../batch-8/findings.tsv#L40) | sent_007631 | `доверенные` | `doverennıye` | `doverennıyı` | әткән, 1925 елда туган, сыер савучы Мәрьямбану Гариф кызы Гарифуллинаның доверенные — КПСС члены, «25 Октябрь» колхозы председателе иптәш Габдулла Хәбибулла |
| [7652 · 12](../batch-8/findings.tsv#L78) | sent_007987 | `буенча` | `buença` | `buyınça` | а һәм 28 стать­я­сы­ның 1 пунк­тын­да күр­сә­тел­гән зат­лар­га карт­лык бу­ен­ча хез­мәт пен­си­я­се­нең ими­ни­ят өле­ше һәм карт­лык бу­ен­ча хез­мәт п |
| [7652 · 19](../batch-8/findings.tsv#L79) | sent_007987 | `буенча` | `buença` | `buyınça` | карт­лык бу­ен­ча хез­мәт пен­си­я­се­нең ими­ни­ят өле­ше һәм карт­лык бу­ен­ча хез­мәт пен­си­я­се­нең туп­лан­ма өле­ше шу­шы стать­я­ның 1 пунк­ты­на |
| [7652 · 31](../batch-8/findings.tsv#L80) | sent_007987 | `буенча` | `buença` | `buyınça` | шу­шы стать­я­ның 1 пунк­ты­на яраш­лы рә­веш­тә бил­ге­лән­гән карт­лык бу­ен­ча хез­мәт пен­си­я­се­нең кө­тел­гән дә­ве­рен­нән чы­гып бил­ге­лә­нә. |
| [7790 · 4](../batch-8/findings.tsv#L99) | sent_008129 | `әл-асляф` | `äl-aslyaf` | `äl-asläf` | Жиде томлы "Вафиййат әл-асляф вә тахиййат әл-ахляф" ("Элгәрләрнең некрологлары һәм аларның киләчәк буы |
| [7790 · 7](../batch-8/findings.tsv#L100) | sent_008129 | `әл-ахляф` | `äl-axlyaf` | `äl-axläf` | Жиде томлы "Вафиййат әл-асляф вә тахиййат әл-ахляф" ("Элгәрләрнең некрологлары һәм аларның киләчәк буыннарга бүләге") (Каза |
| [7990 · 2](../batch-8/findings.tsv#L124) | sent_008332 | `подпольедә` | `podpolʼyeda` | `podpolʼyedä` | Тирән подпольедә, партиянең Стокпольм һәм Лондон съездларында, авыр төрмә шартларында, Ар |
| [9067 · 36](../batch-10/findings.tsv#L12) | sent_009417 | `сентяберендэ` | `sentyaberende` | `sentäberende` | ында: васыятьнамә таныклыгы яки ышанычнамә таныклыгы”, 2020 нче елның 11 сентяберендэ кабул ителгән 53 нче номерлы карарын; 2. |

<a id="c06"></a>

## C06 · Loan stems, printed variants and ц before a suffix

**Applied in SQLite** for 15 ledger corrections and 30 supplemental occurrences in 43 pairs. [All 45 changes with context](C06-comparison.tsv) · [Application record](C06-applied.json). The seven already-correct comparisons are unchanged. The contextual reviews for йанлыг and катибе use N where their previous origin was U.

- The 14 курсәт- forms use the k of күрсәт- and retain printed у as in [row 1,396](../review-1-5/judgment.md#L759). At 6,989 keep the markup in `сәр*-*катибе` and read the last part like сәркатибе in 6,826. The three Аркасыман passages describe arched windows. The [architectural context](https://okn.tatarstan.ru/rus/file/pub/pub_2279882.pdf#page=180) identifies the loan арка, with k under §19. In суперлига, г belongs to лига, giving g under §15.
- The 16 нак and Нак occurrences emphasize a phrase or quantity, as in [rows 1,317 and 1,597](../review-1-5/judgment.md#L789). Row 13,898 uses it twice, once for the exact distance and once for the sparse crop. Row 9,902 prints нәкь with the vowel of нәкъ. Use q throughout, preserving the written vowels. The separate fragment in тый-нак at 6,401 already has q.
- Both калур passages gloss the verb with калыр. Row 5,958 gives the same component in Мәнзурйанлыг and йанлыг, supporting the same final ğ. Section 20 gives modern aq-a → ağa. The [historical verse](https://uzbekliterature.uz/sites/default/files/1.pdf#page=92) and [novel title](https://dergipark.org.tr/tr/download/article-file/749072#page=2) attest aqa. Preserve historical к as q following [C17](../review-1-5/clear.md#c17) and current row 4,692.
- The three авбзацында forms preserve the additional в. The [card’s reading of §37](../../../DATASET_CARD.md#L267) gives stem-final s before -ында. The separate numeral question in бнчы at 7,101 belongs to [C18](#c18). Keep it outside this decision, including the parallel at 25,845.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5958 · 30](../batch-6/findings.tsv#L107) | sent_006267 | `йанлыг` | `yanlıg` | `yanlığ` | тма дөрес түгел. Чөнки «Бакырган китабы»ның иске басмаларында ул «Мансур йанлыг» (Мансур кебек) дип басылган һәм бу очракта суфичылык каһарманнарыннан М |
| [6188 · 17](../batch-7/findings.tsv#L24) | sent_006500 | `курсәтәләр` | `qursätälär` | `kursätälär` | лаешлы булуы* — *болар, нигездә, композиторның зур талант иясе икәнлеген курсәтәләр.* *Вокаль лирика белән мавыгуы һәм аның Х.Вәлиуллин иҗатында усеп китү к |
| [6720 · 22](../batch-7/findings.tsv#L81) | sent_007039 | `курсәтергә` | `qursätergä` | `kursätergä` | булган һәр кешенең, (узара салымнан азат ителгән гражданнар категориясен курсәтергә) һәм алдагы эшләрне утәу буенча һәм җирле әһәмияттәге мәсьәләләрне хәл и |
| [6864 · 7](../batch-7/findings.tsv#L96) | sent_007188 | `курсәтә` | `qursätä` | `kursätä` | Шушыннан чыгып үземнен чыгышымда мин хезмәт курсәтә торган участокта урнашкан организация директорлары һәм җитәкчелек итүче |
| [6989 · 46](../batch-7/findings.tsv#L111) | sent_007314 | `катибе` | `qatibe` | `katibe` | икасы халыклары телләре турында» гы Законны гамәлгә ашыру комитеты сәр*-*катибе Ким Миңнуллинга рәхмәтлемен. |
| [7101 · 40](../batch-8/findings.tsv#L16) | sent_007427 | `авбзацында` | `avbzatsında` | `avbzasında` | әндәге эчтәлекле үзгәрешләр кертергә: — 8 нче статьяның 3 нче пункт бнчы авбзацында. |
| [7934 · 25](../batch-8/findings.tsv#L116) | sent_008274 | `Аркасыман` | `Arqasıman` | `Arkasıman` | аж тәрәзәләре арасы биеклегенең 2/3 өлешеннән зуррак булырга тиеш түгел. Аркасыман тәрәзәләр булганда этаж тәрәзәләре арасында урнашкан конструкцияләрнең б |
| [8362 · 35](../batch-9/findings.tsv#L41) | sent_008709 | `калур` | `kalur` | `qalur` | тәр» кеше толмас, адәм улы мәңге калмас), "Йалнук оглы йокадур, эдгү аты калур" (Адәм улы югалыр, изге аты калыр). |
| [8822 · 21](../batch-9/findings.tsv#L91) | sent_009172 | `нак` | `nak` | `naq` | тацияләнүче сыйныфларның эксплоататорларга каршы көрәштәге көчсезлеге дә нак шулай ук, котылгысыз рәвештә, яхшы ахирәт тормышына ышануны тудырган. |
| [9192 · 10](../batch-10/findings.tsv#L35) | sent_009545 | `нак` | `nak` | `naq` | ә ни өчен аристократиянең деизмына һәм материализмга капмакаршы буларак, нак әнә протестант секталары, Стюартларга каршы көрәш өчен байрак та, сугышч |
| [9635 · 35](../batch-10/findings.tsv#L72) | sent_009996 | `курсәтү` | `qursätü` | `kursätü` | явызлыкларга изгелек белән каршы булу, сүздэн бигрәк гамәл белән яхшылык курсәтү кирәк»,- дип язган күренекле мәгърифәтчебез Р. Фәхретдин. |
| [9681 · 10](../batch-10/findings.tsv#L75) | sent_010042 | `суперлига` | `superliğa` | `superliga` | нәри эшчәнлегендәге казанышлары һәм 2019 ел сезоны чирәмдә хоккей буенча суперлига ир-ат командалары арасында Россия чемпионатында спортчыларның югары күрс |
| [9712 · 21](../batch-10/findings.tsv#L84) | sent_010073 | `курсәткечләр` | `qursätkeçlär` | `kursätkeçlär` | м, чыгымнар 2616,53мең сум күләмендә үтәлеше турындагы хисапны түбәндәге курсәткечләр белән расларга : - 2018 елның беренче яртыеллыгында Шильнәбаш авыл җирле |
| [9902 · 37](../batch-10/findings.tsv#L113) | sent_010264 | `нәкь` | `näk` | `näq` | нигә шундый варианты кулланылу да күзәтелә.Мондый биремнәр сүзнең төгәл,нәкь язучы теләгән мәгьнәне бирү өчкн хезмәт итүе турында нәтиҗә чыгаралар. |
| [9971 · 18](../batch-10/findings.tsv#L120) | sent_010333 | `ака` | `aka` | `aqa` | сүзлегендә Болгар чорына бәйләнешле лирик җырлар да (мәсәлән, «Этил суы ака торур»... һ.б.) теркәлгәнлеген исәпкә алганда һәм иксез-чиксез дүртьюллы |

<a id="c07"></a>

## C07 · Learned stems and prayers with ğ

**Applied in SQLite** for 15 ledger findings and 18 supplemental occurrences in 25 pairs. [All 33 changes and nine unchanged examples](C07-comparison.tsv) · [Application record](C07-applied.json). Each correction changes one g to ğ. Both quoted variants at 942 remain unchanged. The contextual review for мәгьлумат-телекоммуникация at 14,694 uses N for the first component where the previous origin was U.

- The 11 җәмагәт forms keep printed а and ә, with ğ as in §39 cämäğät and [earlier decisions](../review-1-5/judgment.md#L755). The eight сагәт forms follow [the card’s treatment of written vowels](../../../DATASET_CARD.md#L100) and row 1,754. For мәгнәсе and four information words, retain ğ through missing or substituted signs, following [мәгьнә](../../../DATASET_CARD.md#L110). Row 11,203 uses мәгълүматны and мәгьлүматны for the same concept.
- Row 942 explicitly compares spellings. Retain the distinct readings in сагәт and мәгнә as in [the first audit](../coverage.tsv#L943). In particular, changing мәгнә would give the same Latin form as the parenthesized мәгънә.
- [NYU’s catalogue](https://sites.dlib.nyu.edu/viewer/books/columbia_aco001488/1) identifies Bulūgh, and [Tatarica](https://tatarica.org/tat/razdely/istoriya/srednie-veka/shheslr/kadyjrgali-bk) identifies Җамигъ әт-тәварих. Use ğ following §16 and the same titles elsewhere in the dataset.
- The [blessings](https://islamweb.net/ar/fatwa/print.php?id=44744) and [call to prayer](https://sunnah.com/hisn/22) establish Arabic ʿayn. The Latin choice follows the [earlier гәләйһи decision](../review-1-5/clear.md#L398). At 19,172 only гәләс-саләәһ changed. It is word 33 counting Arabic vowel marks with their letters and internal apostrophes with their words. The damaged mixed-script second formula remains for its own batch.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5069 · 18](../batch-6/findings.tsv#L8) | sent_005368 | `Булуге-л-гарәб` | `Buluge-l-ğaräb` | `Buluğe-l-ğaräb` | әми», «Укыянус»ларга мөрәҗәгать иттем, керештә гарәпләр хакында язганым «Булуге-л-гарәб фи әхвали-л-гарәб», «Әл-гарәб каблә-л-Ислам», «Тариху әдәби әл-лөгати» к |
| [5296 · 44](../batch-6/findings.tsv#L42) | sent_005599 | `мәгнәсе` | `mägnäse` | `mäğnäse` | әк,пар ат-аның хыялы,Казанга өйгергән хыялы,теләк омтылышы.Аның символик мәгнәсе дә шунда” |
| [5960 · 9](../batch-6/findings.tsv#L108) | sent_006269 | `сагәт` | `sagät` | `sağät` | Шуңа күрә дирижабльдә баручылар өчен Кояш чыгу һәр 24 сагәт саен түгел, бәлки ешрак була башлаган; аннан Нью-Йоркка таба, көнбатышка |
| [5960 · 32](../batch-6/findings.tsv#L109) | sent_006269 | `сагәт` | `sagät` | `sağät` | көнлек хәрәкәте уңаена таба киткәндә, андагы юлчылар өчен Кояш чыгуы 24 сагәт саен түгел, бераз соңгарак кала башлаган, Кояш чыгуы сирәкләнгән. |
| [6474 · 9](../batch-7/findings.tsv#L54) | sent_006789 | `гәнһәә` | `gänhää` | `ğänhää` | Хак дин тарату юлында да аның Хәдичә (радыяллаһу гәнһәә) исемле хатыны, Зәйд ибне Сабит (радыяллаһу гәнһү) исемле хезмәтчесе, Әб |
| [6474 · 16](../batch-7/findings.tsv#L55) | sent_006789 | `гәнһү` | `gänhü` | `ğänhü` | ың Хәдичә (радыяллаһу гәнһәә) исемле хатыны, Зәйд ибне Сабит (радыяллаһу гәнһү) исемле хезмәтчесе, Әбу Талиб исемле абыйсының бик яшь улы Гали ибне Әбу |
| [6474 · 31](../batch-7/findings.tsv#L56) | sent_006789 | `гәнһү` | `gänhü` | `ğänhü` | , Әбу Талиб исемле абыйсының бик яшь улы Гали ибне Әбу Талиб (радыяллаһу гәнһү) һәм якын дусты Әбу Бакер Әс-Сыйддикътан (радыяллаһу гәнһү) башка бернин |
| [6474 · 39](../batch-7/findings.tsv#L57) | sent_006789 | `гәнһү` | `gänhü` | `ğänhü` | б (радыяллаһу гәнһү) һәм якын дусты Әбу Бакер Әс-Сыйддикътан (радыяллаһу гәнһү) башка бернинди дә булышучылары булмый. |
| [7939 · 30](../batch-8/findings.tsv#L117) | sent_008279 | `гәләс-саләәһ` | `gäläs-salääh` | `ğäläs-salääh` | ачык итеп, сузып, ике сүзне бергә кушмыйча, һәрберсен аерып әйтү, Хәййә гәләс-саләәһ дигән сүзләрне уң якка таба карап һәм Хәййә гәләл-фәләәһ дигән сүзләрне |
| [7939 · 39](../batch-8/findings.tsv#L118) | sent_008279 | `гәләл-фәләәһ` | `gäläl-fälääh` | `ğäläl-fälääh` | рып әйтү, Хәййә гәләс-саләәһ дигән сүзләрне уң якка таба карап һәм Хәййә гәләл-фәләәһ дигән сүзләрне сул якка карап әйтү – мөстәхәб. |
| [8170 · 3](../batch-9/findings.tsv#L12) | sent_008515 | `Җамигь` | `Camig` | `Camiğ` | Кадыйргали бәкнең «Җамигь әт-тәварих»ы шул эшчәнлекне Идел буенда, Казан төбәгендә җанландыруның б |
| [8222 · 1](../batch-9/findings.tsv#L18) | sent_008569 | `Җәмагәт` | `Cämagät` | `Cämağät` | Җәмагәт ашханәләре, яслеләр, балалар бакчалары — бу үрентеләрнең үрнәкләре әнә ш |
| [8222 · 27](../batch-9/findings.tsv#L19) | sent_008569 | `җәмагәт` | `cämagät` | `cämağät` | мый торган һәм эштә хатын-кызны азат итәргә сәләтле булган, хатын-кызның җәмагәт производствосындагы һәм җәмагәт тормышындагы роле буенча ирләр белән бер |
| [8222 · 30](../batch-9/findings.tsv#L20) | sent_008569 | `җәмагәт` | `cämagät` | `cämağät` | азат итәргә сәләтле булган, хатын-кызның җәмагәт производствосындагы һәм җәмагәт тормышындагы роле буенча ирләр белән бер тигезсезлеген киметергә һәм юкк |
| [8777 · 27](../batch-9/findings.tsv#L90) | sent_009127 | `мәглүматларны` | `mäglümatlarnı` | `mäğlümatlarnı` | ләр хакында «Чингизхан» хезмәтен язган Англия тарихчысы Горальд Лэмб та, мәглүматларны Русия тарихчылары чыганакларыннан алгангамы, мангуллар белән Идел буе бо |

<a id="c08"></a>

## C08 · Hamza and consonant softness

**Applied in SQLite** for 12 ledger findings and six supplemental occurrences in 15 pairs. [All 18 changes with context](C08-comparison.tsv) · [Application record](C08-applied.json). All preserve the Cyrillic. The four occurrence reviews of Җәлилнефть use N for the Tatar compound where the previous origin was U. The borrowed component keeps neftʼ.

- At 5,704 the cooking gloss lists infinitives. Read готовитъ as готовить, with soft т as in мытъ → mıtʼ in the washing gloss. In печь the final sign has a grammatical function. Compare повлечь → povleç in rows 5,415 and 7,747. The separate [source question](source-review.md#L63) remains open.
- [Russian grammar, p. 9](https://in.lit.msu.ru/media/Ulysses/tatyana.legotina/2018/%D0%9C%D1%8F%D0%B3%D0%BA%D0%B8%D0%B9_%D0%B7%D0%BD%D0%B0%D0%BA.pdf#page=9) explains why final ь after ш, щ or ч adds no softness. Under PDF §§12, 28, 35–36 omit the trailing apostrophe in слышишь, Сортсемовощь, РОССОШЬ, печь and сволочь. The [regional place list](https://dns2.bialapodlaska.pl/ru/trasy) also gives Россошь and Славатыче. In изъяснительные, record the separating ъ with the glide alone, as in изъятием at 12,108. Keep the mark on л.
- The four occurrences of Җәлилнефть are the only ones among 323 words containing нефть without neftʼ. In row 14,869 the same sentence has neftʼ-gaz and Tatneftʼ. For the given name in Камалетдинов Альфрид Шәйхетдин улы apply the [Tatar name decision](../../../DATASET_CARD.md#L301).
- Follow [the hamza policy](../../../DATASET_CARD.md#L238) for таифәләре, кәбаир and әл-Маидә. [Quran 63:11](https://quran.com/ar/al-munafiqun/11) identifies both hamzas at 7,046, as at 51. The [sura title](https://quran.com/ar/al-maidah/3) repeats the name in row 637 with the article attached. Preserve written а in таэмин under [the variant rule](../../../DATASET_CARD.md#L243). The article, hyphens and repeated vowels remain unchanged.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5704 · 16](../batch-6/findings.tsv#L80) | sent_006010 | `готовитъ` | `gotovit` | `gotovitʼ` | зләренең мәгънә ягыннан аермаларын күрсәтеп бару да (пешерергә — варить, готовитъ, печь; юарга — стирать, мытъ), рус телендә эквивалентлары булмаган сүзлә |
| [5812 · 27](../batch-6/findings.tsv#L91) | sent_006119 | `изъяснительные` | `izʼyasnitelʼnıye` | `izyasnitelʼnıye` | ы ачыклавы; аналитик һәм синтетик төрләре булуы; рус телендә придаточные изъяснительные предложения дип аталуы 62 нче күнегү, кушма җөмлә-дәге иярчен җөмләләрне |
| [6865 · 24](../batch-7/findings.tsv#L97) | sent_007189 | `Сортсемовощь` | `Sortsemovoşçʼ` | `Sortsemovoşç` | а утырту өчен билгеләнгән һәм шулай ук орлыкчылык колхозлары тарафыннан «Сортсемовощь» һәм «Главконсерв» белән контрактация договорлары буенча салынган орлыкл |
| [7015 · 21](../batch-8/findings.tsv#L2) | sent_007340 | `таифәләре` | `taifäläre` | `taʼifäläre` | сендә әйтеп китә: «Һәр милләт – нәсараи булсын, яһүд булсын, хәтта мәҗүс таифәләре дә, атабабаларының зиратларын мөкаддәс санап, мөмкин кадәр тәрбияле тота |
| [7046 · 19](../batch-8/findings.tsv#L7) | sent_007372 | `ләй-йүәххируллаһү` | `läy-yüäxxirullahü` | `läy-yüʼäxxirullahü` | һиссәләмнең алтмыш өч ел дөньяда гомер итүен «Мүнәфикун» сүрәсендәге «вә ләй-йүәххируллаһү нәфсән изә җәә-ә әҗәлүһә» (әгәр Аллаһының әҗәле килсә, Ул сезнең һичбере |
| [7046 · 22](../batch-8/findings.tsv#L8) | sent_007372 | `җәә-ә` | `cää-ä` | `cää-ʼä` | яда гомер итүен «Мүнәфикун» сүрәсендәге «вә ләй-йүәххируллаһү нәфсән изә җәә-ә әҗәлүһә» (әгәр Аллаһының әҗәле килсә, Ул сезнең һичберегездән әҗәлне кич |
| [7430 · 33](../batch-8/findings.tsv#L60) | sent_007763 | `таэмин` | `täʼmin` | `taʼmin` | лыгы хөрмәтенә алынган Пекләмәләрне уңышлы үтрү өчен киң көрәш оештыруны таэмин итерга. |
| [8020 · 20](../batch-9/findings.tsv#L4) | sent_008363 | `кәбаир` | `käbair` | `käbaʼir` | ка әсәрләр – З. Бигиевнең «Өлүф яки гүзәл кыз Хәдичә» (1886) һәм «Гөнаһе кәбаир» (1890) детектив романнары, Р. Фәхретдиннең «Сәлимә яки гыйффәт» (1899) |
| [8272 · 40](../batch-9/findings.tsv#L29) | sent_008619 | `слышишь` | `slışişʼ` | `slışiş` | рның радиосының үзе билгеләгән дулкынына (радиоволны) кереп: Я сова, как слышишь, я сова, раз, два, три, - дигән сүзләр әйтә, алардан чыккач, миннән кызы |
| [8702 · 45](../batch-9/findings.tsv#L78) | sent_009051 | `әл-Маидә` | `äl-Maidä` | `äl-Maʼidä` | н бергә биреп бетердем һәм риза булып Ислам динен сезгә ихтыяр кылдым" ("әл-Маидә" сүрәсе, Знче аять). |
| [9568 · 5](../batch-10/findings.tsv#L70) | sent_009927 | `Җәлилнефть` | `Cälilneft` | `Cälilneftʼ` | ПОСТАНОВЛЕНИЕ КАРАР « 13 » май 2019 ел № 105 «Җәлилнефть» идарәсенең Көнчыгыш- Сөләй мәйданында 2018-2019 елларда скважиналар төз |
| [9718 · 11](../batch-10/findings.tsv#L85) | sent_010079 | `Альфрид` | `Alʼfrid` | `Alfrid` | Хәйруллин Насыйбулла Хәйрулла улы, председатель урынбасары Камалетдинов Альфрид Шәйхетдин улы, секретаре Алиева Рушания Зыятдин кызы, комиссия членнары: |

<a id="c09"></a>

## C09 · Russian -ия in titles, names and glosses

**Applied in SQLite** for 20 ledger findings and 21 additional occurrences in 39 pairs. [All 41 changes and six unchanged comparisons](C09-comparison.tsv) · [Application record](C09-applied.json). Of the 41 reviews, 36 were new and five retained ts while changing the Russian ending in existing reviews. The [card’s language rule](../../../DATASET_CARD.md#L185) applies iya to Russian wording and keeps the §33 Tatar iä default where the evidence is mixed.

- At 6,430 the first occurrence is the Tatar инспекциясенең with s and compact iä. The Russian heading ГОСУДАРСТВЕННАЯ ЖИЛИЩНАЯ ИНСПЕКЦИЯ takes İNSPEKTSİYA. At 6,692 only the Russian parenthesis теория относительности changes. Keep the inflected Tatar теориясенең.
- The [suffix outside a title](../../../DATASET_CARD.md#L973) leaves its wording intact in «Молодая гвардия»не at 7,059. Keep the Tatar form in Яшь гвардия at 8,113. Similarly use kompaniya in Сетевая компания and keep kompaniä in Генерацияләүче компания. Use Tatariya in all nine occurrences of the newspaper names Красная Татария and Советская Татария. The bare place name and Бөек Татария stay compact.
- Row 7,089 has two Russian endings. Preserve the printed возне- in вознекновения. At 10,103 both encyclopedia titles agree with the pair in 2,565. At 7,913 the gloss pair follows [the earlier decision at 2,625](../review-1-5/judgment.md#L470). Its separate мировоззрение decision belongs to C11.
- Row 13,594 has a single parenthetical информация after мәгълүматлар. It could be a translation or a synonym used in Tatar. With no Russian grammatical cue or series of bilingual entries, keep informatsiä under the [mixed-context default](../../../DATASET_CARD.md#L967). The Russian programme Информация для всех takes İnformatsiya at 6,903 and 25,584.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5093 · 18](../batch-6/findings.tsv#L12) | sent_005392 | `компания` | `kompaniä` | `kompaniya` | ладчик, эшмәкәрлек —‘предпринимательство', икътисад ‘экономика”, ширкәт-‘компания”, сәнәгать—‘промышленность', менеджмент, маркетинг, индексация, бонус, б |
| [6144 · 24](../batch-7/findings.tsv#L11) | sent_006456 | `История` | `İstoriä` | `İstoriya` | лауларына бәйле хезмәтләрнең иң бае һәм тулысы – Мовсес Каганкатвациның «История агван» хезмәтенә [Каганкатваци, 1861] дә мөрәҗәгать итә. |
| [6430 · 34](../batch-7/findings.tsv#L52) | sent_006745 | `ИНСПЕКЦИЯ` | `İNSPEKTSİÄ` | `İNSPEKTSİYA` | әүнең административ регламентына 3 нче кушымта «ГОСУДАРСТВЕННАЯ ЖИЛИЩНАЯ ИНСПЕКЦИЯ |
| [6510 · 16](../batch-7/findings.tsv#L58) | sent_006828 | `империя` | `imperiä` | `imperiya` | езмәтләре турында безнең заман тарихчысы Сергей Кравченко үзенең «Кривая империя и когда врут учебники истории» дигән шактый саллы хезмәтендә: «А ведь ес |
| [6573 · 16](../batch-7/findings.tsv#L62) | sent_006891 | `тюркология` | `tyurkologiä` | `tyurkologiya` | чыккан орфоэпик сүзлекләрдәге билгеләр кулланылды; икенчедән, «Советская тюркология» журналы редакциясе тарафыннан кабул ителгән латиница нигезендәге халыка |
| [6692 · 11](../batch-7/findings.tsv#L76) | sent_007011 | `теория` | `teoriä` | `teoriya` | йн — хәзерге заманның иң бөек физикларыннан берсе, нисбилек теориясенең (теория относительности) авторы, һәрбер культуралы кешегә билгеле булган галим. |
| [6903 · 17](../batch-7/findings.tsv#L101) | sent_007227 | `Информация` | `İnformatsiä` | `İnformatsiya` | чләр катнашында Халыкара җирле халыклар телләре унъеллыгы һәм ЮНЕСКОның «Информация для всех» хөкүмәтара программасы кысаларында «Всемирная сокровищница род |
| [7059 · 26](../batch-8/findings.tsv#L11) | sent_007385 | `гвардия` | `gvardiä` | `gvardiya` | ен һәм тирәнтен уйлап сызылган планны - яшерен комсомол оешмасы «Молодая гвардия»не төзү планын ачып салганда, Олегның сүзләре немец оккупантларга каршы |
| [7089 · 28](../batch-8/findings.tsv#L13) | sent_007415 | `История` | `İstoriä` | `İstoriya` | Паркерның «Мең ел түбән төшеп Татарлар тарихы» һәм «Татары» исеме белән «История вознекновения великого народа», Горальд Лэмбның «Чингизхан» хезмәте һәрд |
| [7089 · 29](../batch-8/findings.tsv#L14) | sent_007415 | `вознекновения` | `vozneknoveniä` | `vozneknoveniya` | ң «Мең ел түбән төшеп Татарлар тарихы» һәм «Татары» исеме белән «История вознекновения великого народа», Горальд Лэмбның «Чингизхан» хезмәте һәрдаим кулымда бу |
| [7183 · 5](../batch-8/findings.tsv#L24) | sent_007509 | `История` | `İstoriä` | `İstoriya` | Хәер, кенәзбикә Ольга хакында «История государства Российского» хезмәтендә Н.М. Карамзин: «Игорь Псковка ясак җ |
| [7214 · 17](../batch-8/findings.tsv#L32) | sent_007540 | `Презентация` | `Prezentatsiä` | `Prezentatsiya` | р хакимлеге» дип исемләнгән картиналар күргәзмәсен тәкъдир итү (2012 ел) Презентация выставки картин, художницы, члена Союза художников РТ М. Нуруллиной «Вла |
| [7663 · 14](../batch-8/findings.tsv#L82) | sent_007999 | `Татария` | `Tatariä` | `Tatariya` | шырулар комитетына (иптәш Гобәйдуллинга), „Кызыл Татарстан“ һәм „Красная Татария“ газеталары редакцияләренә (иптәшләр Әхмәтовка һәм Козловка) бурыч йөклә |
| [7913 · 21](../batch-8/findings.tsv#L114) | sent_008253 | `идеология` | `ideologiä` | `ideologiya` | лмиләр, алар арасында булган идеологик көрәш, ике мәсләк (мировоззрение, идеология) каршылыкларын бетерү һәм адәм баласына чын Хакыйкатьне ачу, дөрес тормы |
| [8015 · 13](../batch-9/findings.tsv#L3) | sent_008358 | `дирекция` | `direktsiä` | `direktsiya` | районының социаль-икътисадый үсешенә зур өлеш керткән өчен «Горьковская дирекция тяги» — «Россия тимер юллары» ААЖ филиалының Әгерҗе эксплуатация локомот |
| [8292 · 30](../batch-9/findings.tsv#L33) | sent_008639 | `энциклопедия` | `entsiklopediä` | `entsiklopediya` | ), «Пушкин и литература народов Советского Союза» (1975), «Лермонтовская энциклопедия» (1976) кебек коллектив хезмәтләрдә урын ала. |
| [8499 · 47](../batch-9/findings.tsv#L57) | sent_008846 | `татароведения` | `tatarovedeniä` | `tatarovedeniya` | .К. Проект первой татарской газеты в Казани // Вестник научного общества татароведения. |
| [8599 · 15](../batch-9/findings.tsv#L66) | sent_008947 | `История` | `İstoriä` | `İstoriya` | гән «Азат Себер» газетасында җаваплы секретарь, Новокузнецк шәһәрендәге «История Кузнецкстроя» редакциясендә оештыручы секретарь, «За большевистскую стал |
| [9162 · 2](../batch-10/findings.tsv#L28) | sent_009515 | `компания` | `kompaniä` | `kompaniya` | «Сетевая компания» ААЖ филиалына Балык Бистәсе РЭСының Идел буе электр челтәрләре филиалын |
| [9907 · 36](../batch-10/findings.tsv#L114) | sent_010269 | `Татария` | `Tatariä` | `Tatariya` | мент буларак төзелгән автобиографиядән һәм «Безнең юл» журналы, «Красная Татария» газетасы өчен язылгав интервью-җаваптан артмый торгандыр. |

<a id="c10"></a>

## C10 · Russian plural adjectives and participles in -ие

**Applied in SQLite** for 21 ledger findings and four additional occurrences in 22 pairs. [All 25 changes and two unchanged comparisons](C10-comparison.tsv) · [Application record](C10-applied.json). The [card’s Russian plural rule](../../../DATASET_CARD.md#L974) gives -iye for -ие and -ıye for -ые. Twenty changes occur in Russian wording such as citations and translations. Five occur in partially translated clauses.

- Row 5,147 has дорогие alongside новые. Keep novıye. In 6,325 the plural ending in Учащиеся precedes -ся. Only the second component changes in Финансово-экономические and булгаро-татарские. The citation Сибирские летописи at 13,268 matches 7,341.
- In the book title at 6,820, Вятские modifies инородцы. Use Vyatskiye. Keep Vyatskie in Вятские Поляныга at 896 and Вятские Поляны станциясеннән at 17,835 under the [integrated place name rule](../../../DATASET_CARD.md#L975).
- At 7,241 the plural participle учитывающие refers back to таләпләр. Compare the Tatar possessive командующие referring to one commander at 7,235. In учредивших адвокатские кабинетлары at 388, 7,340, 15,571 and 20,141 the Russian adjective retains plural inflection. The Tatar suffix on кабинетлары stays unchanged.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5147 · 21](../batch-6/findings.tsv#L18) | sent_005447 | `давшие` | `davşie` | `davşiye` | ь), күңел күзләремә матурлык буяулары биргән (души глазам красоты краски давшие) бу кадерле минутларны мин бик еш искә төшерәм (эти дорогие минуты я оче |
| [5147 · 31](../batch-6/findings.tsv#L19) | sent_005447 | `дорогие` | `dorogie` | `dorogiye` | расоты краски давшие) бу кадерле минутларны мин бик еш искә төшерәм (эти дорогие минуты я очень часто вспоминаю; ис — память; искә төшерү — вспоминать). |
| [5480 · 46](../batch-6/findings.tsv#L59) | sent_005785 | `Финансово-экономические` | `Finansovo-ekonomiçeskie` | `Finansovo-ekonomiçeskiye` | истлар, беренчеләрдән булып, махсус сүзлекләр әзерли [Юридик...; Амиров; Финансово-экономические...]. |
| [5530 · 29](../batch-6/findings.tsv#L64) | sent_005835 | `перешедшие` | `pereşedşie` | `pereşedşiye` | аменке государственные служилые определенные к корабельный работе татары перешедшие из разных уездов»,— диелгән. |
| [5848 · 27](../batch-6/findings.tsv#L98) | sent_006155 | `Татарские` | `Tatarskie` | `Tatarskiye` | за губерналарыннан мишәрләр, морзалар күчерелеп утыртыла (Арсланов Л. Ш. Татарские говоры правобережных районов Татарской и Чувашской АССР: дис. ... канд. |
| [6088 · 35](../batch-7/findings.tsv#L8) | sent_006399 | `прочие` | `proçie` | `proçiye` | емонтлау (электр товарларын сатып алу һәм урам яктырткычларын урнаштыру) прочие расходы по содержанию уличного освещения); 09. |
| [6325 · 7](../batch-7/findings.tsv#L40) | sent_006637 | `Учащиеся` | `Uçaşçiesya` | `Uçaşçiyesya` | 2\) Дәрестә кулланырга тиешле кагыйдәләрне искә төшерү * (Учащиеся вспоминают правила поведения на уроке): * \- Бүгенге әдәбият дәресебезне |
| [6688 · 8](../batch-7/findings.tsv#L73) | sent_007007 | `Исторические` | `İstoriçeskie` | `İstoriçeskiye` | 2004 елда Казан дәүдәт университеты нәшриятында басылып чыккан «Исторические и лингвистические условия формирования тюрко-татарского литературного яз |
| [6688 · 10](../batch-7/findings.tsv#L74) | sent_007007 | `лингвистические` | `lingvistiçeskie` | `lingvistiçeskiye` | лда Казан дәүдәт университеты нәшриятында басылып чыккан «Исторические и лингвистические условия формирования тюрко-татарского литературного языка золотоордынско |
| [6820 · 8](../batch-7/findings.tsv#L92) | sent_007142 | `Вятские` | `Vyatskie` | `Vyatskiye` | Ул заманнарда яшәгән бабаларыбыз турында А. Анастасиевның «Вятские инородцы и их школы» дигән китабында татар халкына бирелгән кызыклы хара |
| [7049 · 18](../batch-8/findings.tsv#L9) | sent_007375 | `другие` | `drugie` | `drugiye` | ан вә Болгар» (Казан, 1897; 1989) һәм С.Шпилевский-ның «Древние города и другие булгаро-татарские памятники в Казанской губернии» (Казан, 1877) дигән ки |
| [7049 · 19](../batch-8/findings.tsv#L10) | sent_007375 | `булгаро-татарские` | `bulgaro-tatarskie` | `bulgaro-tatarskiye` | олгар» (Казан, 1897; 1989) һәм С.Шпилевский-ның «Древние города и другие булгаро-татарские памятники в Казанской губернии» (Казан, 1877) дигән китапларында Алтын У |
| [7075 · 21](../batch-8/findings.tsv#L12) | sent_007401 | `Тюркские` | `Tyurkskie` | `Tyurkskiye` | ә мөмкин (к. мәсәлән, Н.А.Баскаковның «Языки народов СССР» сериясендәге «Тюркские языки» томына (М. 1966) кереш сүзен: аңда төрки телләрдә җенес категория |
| [7241 · 17](../batch-8/findings.tsv#L35) | sent_007569 | `учитывающие` | `uçitıvayuşçie` | `uçitıvayuşçiye` | нда комплекслы соратып алу түгел бирелә 2.16.Башка таләпләр, шул исәптән учитывающие үзенчәлекләре муниципаль хезмәтләр күрсәтүнең буенча экстерриториальному |
| [7274 · 23](../batch-8/findings.tsv#L39) | sent_007603 | `ревизские` | `revizskie` | `revizskiye` | гомуми халык санын алу уздырылган; даими рәвештә ревизия тасвирламалары (ревизские сказки), өстәвенә мөселман авылларында имамнарыбыз тарафыннан ел саен ме |
| [7340 · 25](../batch-8/findings.tsv#L43) | sent_007670 | `адвокатские` | `advokatskie` | `advokatskiye` | иусов белән шөгыльләнүче хосусый практика җитәкчесе, адвокат, учредивших адвокатские кабинетлары һәм башка затлар белән шөгыльләнүче хосусый практика җитәкче |
| [7341 · 42](../batch-8/findings.tsv#L44) | sent_007671 | `Сибирские` | `Sibirskie` | `Sibirskiye` | оходына соңрак Уралда Строгоновларның 300 кешелек сугышчылары да өстәлә (Сибирские летописи, 1907, с.346). |
| [7346 · 23](../batch-8/findings.tsv#L45) | sent_007676 | `советские` | `sovetskie` | `sovetskiye` | ияләр сагында төрки телле совет язучылары: Мөхтәр Ауэзов» («Тюркоязычные советские писатели на страже национальных традиций: Мухтар Ауэзов») дигән доклад б |
| [8082 · 9](../batch-9/findings.tsv#L8) | sent_008426 | `Фантастические` | `Fantastiçeskie` | `Fantastiçeskiye` | әмнәр сугышы» авторның Мәскәүдә «Правда» нәшриятында 1979 елда басылган «Фантастические произведения» исемле җыентыгыннан, ә «Күренмәс кеше» романы Мәскәүнең «Х |
| [9834 · 23](../batch-10/findings.tsv#L104) | sent_010196 | `Археологические` | `Arxeologiçeskie` | `Arxeologiçeskiye` | әләренә багышланган «Рождествено авылы янындагы археологик истәлекләр» («Археологические памятники у села Рождествено». |
| [9977 · 12](../batch-10/findings.tsv#L121) | sent_010339 | `Политические` | `Politiçeskie` | `Politiçeskiye` | «Фәннәр академиясе тәрҗемәчесе» дип атаган Борис Волков латин теленнән «Политические и нравоучительные басни Пильпая, философа индийского» дигән исем белән т |

<a id="c11"></a>

## C11 · Russian nouns in -ие, pronouns and other Russian forms

**C11 resolved.** [Part 1 decisions](C11-part1-applied.json) · [Original proposals and comparisons](C11-comparison.tsv). The table below preserves the initial proposals. The six cases in the discussion of ц and vowel glides have the following decisions.

- Applied cases 1 and 5 in SQLite. Row 5,712 now uses Kontsept in the article title. Row 7,173 uses oxranyayemuyu for охраняемую.
- Kept cases 2, 3, 4 and 6 unchanged by request. Retain konsepta in В поисках концепта at 6,819, sex in литейный цех at 6,705, konfidensialʼnogo at both 7,173 and 17,309, and sex in Столярный-пояльный цех at 20,963. The two titles with концепт thus have different readings by occurrence.
- [Part 2 applied](C11-part2-applied.json) all [16 occurrences](C11-part2-comparison.tsv) across 14 pairs, covering ten nouns and six pronouns. Twelve are ledger findings and four are supplemental.

- Six occurrences of the Russian first-person pronoun take ya or Ya. Compare [row 136](../review-1-5/clear.md#L204). The roll-call replies «я», «здесь», «туточки» at 13,065 confirm the Russian reading. Both alternatives at 5,028 keep Tatar yä. The earlier reference to row 2,700 in the batch findings concerns a broken word, so it provides no pronoun evidence.
- Under the [Russian wording rule](../../../DATASET_CARD.md#L967), Открытие Хазарии at 12,309 repeats 9,952. In 18,695 both Путешествие and принятие occur in a single Russian book title. In 7,913 the gloss after мәсләк matches [row 2,625](../review-1-5/judgment.md#L470). At 6,692 the earlier теория относительности supports a second Russian gloss in the same pair.
- The standalone glosses түбәнге аң (Подсознание) and ябырылуы (нашествие) at 8,897 and 9,750 look like translations. Each has weaker evidence than a series of bilingual entries. Both were approved with -iye.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5147 · 33](../batch-6/findings.tsv#L20) | sent_005447 | `я` | `yä` | `ya` | авшие) бу кадерле минутларны мин бик еш искә төшерәм (эти дорогие минуты я очень часто вспоминаю; ис — память; искә төшерү — вспоминать). |
| [5501 · 8](../batch-6/findings.tsv#L60) | sent_005806 | `Я` | `YÄ` | `Ya` | Әсәр, Рәшит Ахунов тарафыннан русчага тәрҗемә ителеп, «Я и город белокаменный» исеме белән «Волга» журналында (Саратов, 1972, № 2 |
| [5697 · 21](../batch-6/findings.tsv#L78) | sent_006003 | `наследие` | `nasledie` | `naslediye` | азый мирасын тирәнрәк өйрәнә һәм шуның нәтиҗәсе буларак аның «Рукописное наследие Р.Фахрутдинова как источник изучения истории татарской общественной мысл |
| [5712 · 15](../batch-6/findings.tsv#L82) | sent_006018 | `Концепт` | `Konsept` | `Kontsept` | , бу катлаулы проблемага багышланган күп хезмәтләрне, Ф.К. Сәгъдиеваның «Концепт труд в лексике и фразеологии» дигән мәкаләсеннән [Сагдеева, 2004] башлап |
| [6203 · 31](../batch-7/findings.tsv#L30) | sent_006515 | `Путешествие` | `Puteşestvie` | `Puteşestviye` | яшәүче кабиләләр, гомумән, кыргыйлар дип уйланылган [Бартольд, с. 44–45; Путешествие Абу Хамида ал-Гарнати, с. 71]. |
| [6692 · 30](../batch-7/findings.tsv#L77) | sent_007011 | `окисление` | `okislenie` | `okisleniye` | химикларның бөтен бер мәктәбенең башлыгы, һавадагы азотны оксидлаштырып (окисление) азотлы ашламалар һәм шартлаткыч матдәләр ясау өчен иң яхшы ысул уйлап т |
| [6705 · 28](../batch-7/findings.tsv#L79) | sent_007024 | `цех` | `sex` | `tsex` | ры, воздушный флот – һава флоты, подъемный кран – күтәрү краны, литейный цех – кою цехы, левые эсеры – сул эсерлар, внутрисоюзный – союз эчендәге, ле |
| [6819 · 38](../batch-7/findings.tsv#L91) | sent_007141 | `концепта` | `konsepta` | `kontsepta` | әлеге мәсьәләне махсус өйрәнүгә багышланаган Ю.Е.Прохоровның «В поисках концепта” (2009) хезмәтенә мөрәҗәгать итәргә тәкъдим итәбез. |
| [7173 · 19](../batch-8/findings.tsv#L22) | sent_007499 | `конфиденциального` | `konfidensialʼnogo` | `konfidentsialʼnogo` | е муниципаль хезмәткәрләргә әлеге статья нигезендә, мәгълүматка ия булып конфиденциального характердагы, әгәр федераль законнар һәм алар отнесены белешмәләрдән, со |
| [7173 · 32](../batch-8/findings.tsv#L23) | sent_007499 | `охраняемую` | `oxranyaemuyu` | `oxranyayemuyu` | законнар һәм алар отнесены белешмәләрдән, составляющим дәүләт һәм бүтән охраняемую федераль законнар серен. |
| [7913 · 20](../batch-8/findings.tsv#L113) | sent_008253 | `мировоззрение` | `mirovozzrenie` | `mirovozzreniye` | , ягъни туры килмиләр, алар арасында булган идеологик көрәш, ике мәсләк (мировоззрение, идеология) каршылыкларын бетерү һәм адәм баласына чын Хакыйкатьне ачу, |
| [8272 · 37](../batch-9/findings.tsv#L28) | sent_008619 | `Я` | `YÄ` | `Ya` | агсум абыйларның радиосының үзе билгеләгән дулкынына (радиоволны) кереп: Я сова, как слышишь, я сова, раз, два, три, - дигән сүзләр әйтә, алардан ч |
| [8272 · 41](../batch-9/findings.tsv#L30) | sent_008619 | `я` | `yä` | `ya` | осының үзе билгеләгән дулкынына (радиоволны) кереп: Я сова, как слышишь, я сова, раз, два, три, - дигән сүзләр әйтә, алардан чыккач, миннән кызыксы |
| [8463 · 19](../batch-9/findings.tsv#L55) | sent_008810 | `я` | `yä` | `ya` | белем бирү оешмалары җитәкчеләре һәм педагоглары өчен «И чувства добрые я лирой пробуждал» республика семинары 2024 елның 18 марты Татарстан Респу |
| [8897 · 39](../batch-9/findings.tsv#L96) | sent_009247 | `Подсознание` | `Podsoznanie` | `Podsoznaniye` | рын, әхлагын камилләштерә.Рухның көчле булуы кешенең аңы һәм түбәнге аң (Подсознание) дөньясына салынган барлык гамәлләрне берләштерә. |
| [9750 · 26](../batch-10/findings.tsv#L88) | sent_010112 | `нашествие` | `naşestvie` | `naşestviye` | ет власте тирәсенә туплаучы һәм аны, — мәсәлән, „14 дәүләтнең” ябырылуы (нашествие) вактындагыга караганда да ныграк һәм һич җимерелмәслек крепостькә әйлән |
| [9952 · 14](../batch-10/findings.tsv#L118) | sent_010314 | `Открытие` | `Otkrıtie` | `Otkrıtiye` | кылыга-буйга йөреп, археологик тикшерүләр уздырган Л. Н. Гумилев үзенең «Открытие Хазарии» дигән хезмәтендә Хазарстан җирләрендә яшәгән халыкларның өч эпо |

<a id="c12"></a>

## C12 · Historical regions, settlements and countries

**Applied in SQLite** for 18 ledger findings and 11 additional occurrences in 26 pairs. [All 29 changes and five unchanged comparisons](C12-comparison.tsv) · [Application record](C12-applied.json). The contextual review of Катарның uses N to match Катар where its origin was unresolved. The comparison records preserve all source letters, joins, repeated words, hyphens and capitalization. The [card](../../../DATASET_CARD.md#L112) and PDF §§15–16, 19–20 distinguish consonants by sound. The evidence column identifies the names and records usage.

- All nine titles with Тәварихы or Тәварихе refer to the Volga region. Use Bolğariä as at 1,301. Keep Bolgariä and Bolgariäse for the Balkan state at 6,448 and 17,927. The five further title occurrences are at 10,036, 12,434, 20,765, 22,667 and 25,804.
- [J02](../review-1-5/judgment.md#L81) records both Bağdad and Bagdad in Tatar publications. The six historical mentions follow Bağdad, including 14,887, 16,814, 21,682 and 24,593. Retain the q of İraq and Qatar in the compound and inflections. Extend the German -au decision to PİLLAU.
- At 26,702 both joined forms of Килдебәкавыл match 5,380. Row 25,958 gives the spaced name twice. Row 6,620 keeps the printed ч distinct from ш in [row 52](../../../DATASET_CARD.md#L994). Row 6,647 uses k in the Romanian place name. At 9,601 keep the historical spelling of Голштиния with the same G as the second component at 4,150.
- Both copies of ОХОЧАЕ at 5,386 take -AYE as printed. The source spelling and repetition are unverified. For Язкилдедән at 7,665 the literary parallel establishes the village name. The proposed ya follows the inferred compound яз + килде under §33.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5177 · 13](../batch-6/findings.tsv#L25) | sent_005478 | `Болгария` | `Bolgariä` | `Bolğariä` | зыйның «Кыйссасел-әнбия» («Пәйгамбәрләр тарихлары»), Мөслимнең «Тәварихы Болгария»се, Мөхәммәд Чәләбинең «Мөхәммәдия»се, Әхмәт Биҗанның «Әнварел-гашыйкыйн |
| [5220 · 34](../batch-6/findings.tsv#L33) | sent_005522 | `Иран-Ирак` | `İran-İrak` | `İran-İraq` | алмый, аларның улларын вә кызларын корабларына төяп Византия, Хазарстан, Иран-Ирак кебек хәлифәт кулында булган коллар базарына илтеп сата. |
| [5231 · 20](../batch-6/findings.tsv#L36) | sent_005533 | `Болгария` | `Bolgariä` | `Bolğariä` | т, гыйлем һәм әдәбият мәйданында Ягъкуб бине Ногман Болгариның «Тәварихе Болгария», Сөләйман Дауд улының «Зөһрәт әр-рийаз...», Таҗетдин бине Йуныс әл-Болг |
| [5268 · 17](../batch-6/findings.tsv#L39) | sent_005570 | `ПИЛЛАУ` | `PİLLAW` | `PİLLAU` | әр дошманның җир гаскәрләре группасын бетерүне дәвам иттеләр һәм 3 майда ПИЛЛАУ шәһәрен һәм крепостен — немецларның Земланд ярымутравындагы соңгы терәк |
| [5380 · 9](../batch-6/findings.tsv#L46) | sent_005684 | `Килдебәкавыл` | `Kildebäqawıl` | `Kildebäkawıl` | Сораштыруга түбәндәге сораулар куелырга мөмкин: — Саба муниципаль районы Килдебәкавыл җирлегендә яшәүчеләрнең мәнфәгатьләренә турыдан-туры кагылучы һәм Килдеб |
| [5380 · 16](../batch-6/findings.tsv#L47) | sent_005684 | `Килдебәкавыл` | `Kildebäqawıl` | `Kildebäkawıl` | әкавыл җирлегендә яшәүчеләрнең мәнфәгатьләренә турыдан-туры кагылучы һәм Килдебәкавыл җирлеге Уставы белән җирле әһәмияттәге сорауларга карый торган; — регион |
| [5386 · 20](../batch-6/findings.tsv#L48) | sent_005690 | `ОХОЧАЕ` | `OXOÇAYI` | `OXOÇAYE` | итеп, 20 дән артык яшәү пунктын алдылар, шул исәптән Харьков өлкәсендәге ОХОЧАЕ, МЕДОВКА, ВЕРХНЯЯ ОРЕЛЬКА, ОХОЧАЕ, МЕЛИХОВКАНЫ, ПАРАСКОВЕЯНЫ, БЕРЕКАНЫ һ |
| [5386 · 24](../batch-6/findings.tsv#L49) | sent_005690 | `ОХОЧАЕ` | `OXOÇAYI` | `OXOÇAYE` | дылар, шул исәптән Харьков өлкәсендәге ОХОЧАЕ, МЕДОВКА, ВЕРХНЯЯ ОРЕЛЬКА, ОХОЧАЕ, МЕЛИХОВКАНЫ, ПАРАСКОВЕЯНЫ, БЕРЕКАНЫ һәм тимер юл станциясе БЕРЕКА. |
| [5402 · 12](../batch-6/findings.tsv#L51) | sent_005706 | `Иракта` | `İrakta` | `İraqta` | нем солдат булуым, Австрия фронтында булуым, аннан Германиядә, Төркиядә, Иракта, Англия-Төркия фронтында булуым, шуннан качып, Истанбул аркылы кайтып, О |
| [5791 · 4](../batch-6/findings.tsv#L89) | sent_006098 | `Багдад` | `Bagdad` | `Bağdad` | 921-922 елларда Идел-Кама Болгарстанына Багдад хәлифәлегеннән килгән илчелек арасында булган Әхмәт бине Фадлан язмалары |
| [5852 · 16](../batch-6/findings.tsv#L99) | sent_006159 | `Болгария` | `Bolgariä` | `Bolğariä` | белергә омтылу Насыйрига аеруча хас. Ул Хисаметдин Мөслиминең «Тәварихе Болгария»сен дә читкә какмый, аның (биредә ул Мәрҗани белән каршылыкка керә) һәрх |
| [6620 · 2](../batch-7/findings.tsv#L67) | sent_006938 | `Кокчетауда` | `Qoqçetawda` | `Kokçetawda` | Әгәр Кокчетауда күптәннән яшәүче беренче очраган кешедән Куйбышевлар турында сорасаң, ал |
| [6647 · 33](../batch-7/findings.tsv#L70) | sent_006965 | `Исакчадагы` | `İsaqçadağı` | `İsakçadağı` | аскәрләренә каршы хәрәкәт итте, Плоешти районын, Сулинадагы, Тульчадагы, Исакчадагы транспортларны һәм нефть салынган баржаларны бомбага тотты. |
| [6748 · 16](../batch-7/findings.tsv#L85) | sent_007069 | `Катарның` | `Katarnıñ` | `Qatarnıñ` | университеты ректоры Ленар Сафин һәм беренче проректор Дмитрий Таюрский Катарның Россия Федерациясендәге Гадәттән тыш илчесе Әхмәт Бен Насер бен Джасем Ә |
| [6766 · 25](../batch-7/findings.tsv#L87) | sent_007088 | `Болгария` | `Bolgariä` | `Bolğariä` | , Таҗетдән Ялчыгол, Хөсәен Әмирханнарның югарыда телгә алынган "Тәварихе Болгария" исемле әсәрләре бергә тупланып, хәзерге татар теленә якынайтып нәшер ит |
| [7665 · 33](../batch-8/findings.tsv#L83) | sent_008001 | `Язкилдедән` | `Yäzkildedän` | `Yazkildedän` | п таң аттыра Хәйдәр,акча дип көчен озатып җибәрә.Аңа өйләнергә кирәк иде.Язкилдедән дә,Түбән авылдан да үзенә яраклы кәләш алмады Хәйдәр.Ул кызны Байголды д |
| [9601 · 15](../batch-10/findings.tsv#L71) | sent_009960 | `Шлезвиг-Голштиниядә` | `Şlezvig-Ğolştiniädä` | `Şlezvig-Golştiniädä` | зиядә герман крестьяннары өчен крепостное право XVI йөзнең яртысыннан, ә Шлезвиг-Голштиниядә XVI йөзнең азагыннан башлап урнашкан, һәм ул крестьяннарга торган саен к |
| [9691 · 28](../batch-10/findings.tsv#L79) | sent_010052 | `Багдад` | `Bagdad` | `Bağdad` | стереп әйтүе, моны дәлилләү өчен ислам диненең үзәкләре саналган борынгы Багдад һәм Әнделес (хәзерге Испания җирендәге гарәп дәүләте) дәүләтләренең прак |

<a id="c13"></a>

## C13 · Tatar names and surnames with ğ, q, k or w

**Applied in SQLite** for 14 C13 findings, two original J01 findings and 57 supplemental occurrences. [All 73 changes across 70 pairs and eight unchanged comparisons](C13-comparison.tsv) · [Application record](C13-applied.json). Updated five existing contextual reviews and inserted 68. The occurrence of СӘНГАТУЛЛИНА now uses N where the previous origin was unresolved. The source and target contexts, reasons and evidence are recorded per occurrence.

- [Azatlıq](https://www.azatliq.org/amp/746367.html) uses Mullanur Waxitov. At 56 and 14,976 the genitive is Waxitovnıñ. Retain the final v of -ov. Of the 57 approved initial W readings, 31 cover five direct references to Mullanur, one gymnasium, ten [Kazan district](https://vahitovsky--tat.sudrf.ru/modules.php?id=13&name=info_court) references, nine [village or rural municipality](https://tatarica.org/tat/razdely/municipalnye-obrazovaniya/municipalnye-rajony/verhneuslonskij-rajon-1/mullanura-vahitova-imeni) mentions, and six [industrial references](https://tatarica.org/ru/razdely/ekonomika/promyshlennost/nehfis-kosmetiks). At 3,035, the industrial identification is inferred from the unusual printed җиркомбинат. At 23,429, preserve both municipal names in the source.
- The [other 26 occurrences of Вахитов](J01-Vakhitov.tsv) also occur in Tatar phrases. Use Waxitov for all 57 under §§30–31 and the [language rule](../../../DATASET_CARD.md#L967). The identity of the namesake has no bearing on the Tatar stem. The export already has Waxit in all 17 standalone Вахит occurrences and Waxitova in both Вахитова occurrences. Count J01 rows 5,994 and 8,929 once each.
- The [card’s Qamali example](../../../DATASET_CARD.md#L292) supports Q for the educator at 5,193 and 19,272. Both retain printed ә. At 5,450 preserve the first Ә and the А after Г in СӘНГАТУЛЛИНА, even though the patronymic begins with Сөн-. Row 3,355 is a Russian bibliography and retains Yakupov. Rows 6,085, 10,346, 13,708 and 16,863 use the surname in Tatar lists.
- The [Ilyazov biography](https://tatarica.org/tat/razdely/nauka/personalii/ilyazov-robert-giniyatullovich) identifies the name stem at 6,711. Keep the printed и and -ович. At 10,655 the initials and office match the Мәмәт chair in 3,613. For both occurrences of Хаҗибәковның, compare the front бәк in Нугайбәков at 542 and Солтанбәков at 1,124. The Azerbaijani sources identify the composers. The Tatar transcription supplies the consonant choice.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5193 · 22](../batch-6/findings.tsv#L27) | sent_005494 | `әл-Кәмали` | `äl-Kämali` | `äl-Qämali` | шы — бөек исламият йолдызы, мәгърифәтче-педагог Зыяэддин бине Җәмаледдин әл-Кәмали хәзрәтләре (1873-1942) нигез ташларын салган “Мәдрәсәи Галия Диния"гә 19 |
| [5225 · 35](../batch-6/findings.tsv#L35) | sent_005527 | `Вахитов` | `Vaxitov` | `Waxitov` | сариатының Баш коллегиясе члены, азык-төлек буенча гадәттән тыш комиссар Вахитов булсагыз, иртәгә, ягъни унынчы августа, үзегезнең туган көнегез икәнен и |
| [5450 · 13](../batch-6/findings.tsv#L58) | sent_005754 | `СӘНГАТУЛЛИНА` | `SÄNĞÄTULLİNA` | `SÄNĞATULLİNA` | ЕГАЛИЕВ Вәли Миңнегали улы - „Спартак" колхозы коммунистлар оешмасыннан, СӘНГАТУЛЛИНА Жәдилә Сөнгатулла кызы, АБДРАФИКОВА Федосия Кузминична - Чүрибураш авылы |
| [6085 · 7](../batch-7/findings.tsv#L7) | sent_006396 | `Якупова` | `Yakupova` | `Yaqupova` | — Рус Әҗәле балалар бакчасында тәрбияләнүчеләр Ландыш Якупова, Рәмзия Гыйльманова һәм Азат Гарипов, Иж-Бубый мәктәбе укучылары Фәүзия |
| [6158 · 22](../batch-7/findings.tsv#L15) | sent_006470 | `Вагыйзов` | `Vagıyzov` | `Wağıyzov` | тендә [17; 113-114б.] Б.Камаловның “Туган җирләр” хикәясен өйрәнгәндә, С.Вагыйзов, Р.Вәлитовалар методикасына нигезләнеп, сүзләрнең мәгънәләрен болай аңла |
| [6711 · 22](../batch-7/findings.tsv#L80) | sent_007030 | `Гиниятуллович` | `Giniätulloviç` | `Ğiniätulloviç` | әре докторы, профессор, ТР Фәннәр академиясе әгъза-корреспонденты Роберт Гиниятуллович Ильязов бик зур ярдәм күрсәтте. |
| [6804 · 4](../batch-7/findings.tsv#L89) | sent_007126 | `Гәбдрәхим` | `Gäbdräxim` | `Ğäbdräxim` | Югары Көектән Кадыйров Гәбдрәхим (1886-1972) бабайның сөйләвенә караганда Бәрәскә авылыннан Түбән Көек ур |
| [8436 · 21](../batch-9/findings.tsv#L52) | sent_008783 | `Вахитов` | `Vaxitov` | `Waxitov` | романнары, Т. Гиззәтнең „Ташкыннар" трилогиясе, Н. Исәнбәтнең „Мулланур Вахитов" драммасы һ. б. белән беррәттән Ф. Хөснинең „Жәяүле кеше сукмагы" романы |
| [8746 · 9](../batch-9/findings.tsv#L86) | sent_009096 | `Вахитов` | `Vaxitov` | `Waxitov` | Шундый сорау туа: буржуаз «советолог»лар әйткәнчә, Мулланур Вахитов милләтчелек рухындагы оешма белән җитәкчелек иткән булгач, 1918 елның ав |
| [9156 · 16](../batch-10/findings.tsv#L26) | sent_009509 | `Вахитов` | `Vaxitov` | `Waxitov` | мындагы 44 нче, Восстание урамындагы 29 нчы, Октябрь урамындагы 50 нче, «Вахитов районы» идарәче компаниясе Пугачев урамындагы 45 нче, Сәетгалиев урамынд |
| [9156 · 23](../batch-10/findings.tsv#L27) | sent_009509 | `Сәетгалиев` | `Säyetgaliev` | `Säyetğaliev` | ы 50 нче, «Вахитов районы» идарәче компаниясе Пугачев урамындагы 45 нче, Сәетгалиев урамындагы 3 нче, Гаспринский урамындагы 31 нче, Тукай урамындагы 102а һ |
| [9208 · 28](../batch-10/findings.tsv#L37) | sent_009561 | `Хаҗибәковның` | `Xacibäqovnıñ` | `Xacibäkovnıñ` | ле композитор, драматург, азәрбайҗан милли операсына нигез салучы Гозәир Хаҗибәковның «Аршин мал алан», «Ул булмаса, бу булсын», аның туганы З. Хаҗибәковның « |
| [9208 · 39](../batch-10/findings.tsv#L38) | sent_009561 | `Хаҗибәковның` | `Xacibäqovnıñ` | `Xacibäkovnıñ` | р Хаҗибәковның «Аршин мал алан», «Ул булмаса, бу булсын», аның туганы З. Хаҗибәковның «Хатынлы – өйләнмәгән» музыкаль комедияләре сәхнәләштерелә. |
| [9458 · 33](../batch-10/findings.tsv#L61) | sent_009815 | `Габбасов` | `Gabbasov` | `Ğabbasov` | Хәсәнов, фәнни хезмәткәрләр иптәшләр Бушуев, Ефимов, Галимҗанов, Вәлиев, Габбасов һәм башкалар үткәрәләр. |

<a id="c14"></a>

## C14 · Other names, initial glides and vowel sequences

**[Applied in SQLite](C14-applied.json).** [All 18 changes in 18 pairs and six unchanged comparisons](C14-comparison.tsv) cover 13 original findings and five additional occurrences. The comparison file includes the relevant evidence and rules for each occurrence. The current column uses the baseline, so row 7,546 still shows the earlier Vaxitov in the surrounding text. C13 already changed that token in SQLite.

- Rows 5,160 and 21,816 both use the printed surname Гейне. The first is Heinrich. [The dispute with Kautsky](https://www.marxists.org/francais/lenin/works/1904/05/unpas.pdf#page=115) identifies Wolfgang in the second. Use Geyne in both following [the earlier J03 decision](../review-1-5/judgment.md#L161).
- The [Kazakh biography](https://www.gov.kz/memleket/entities/mfa-turkmenbashi/press/news/details/797138) identifies Нұрлан Ноғаев at 8,219. Retain the printed у and use ğ. For Камил Нугаев at 3,654, 17,757 and 20,221 and Марат Нугаев at 11,645, [a study of Tatar names](https://files.preslib.az/projects/turklib/jurnallar/sovet_turkologiya/sovtur_1984_5.pdf#page=26) derives Нугаев from Нугай. All 24 standalone Нугай or нугай occurrences use ğ. The surname reading follows §§15–16 and 66 by analogy.
- Keep the written vowels in Ергобәкнең. Kazakh Latin writes [Qūlbek Ergöbek](https://adyrna.kz/lt/post/37134) and [Erlan](https://www.gov.kz/org/mfa-kazan/about/structure/people/6149?lang=en) with E. [Сыздық](https://library.beyneu.kz/uploads/files/books/pdf/5531a5834816222280f20d1ef9e95f69/0a8005f5594bd67041f88c6196192646/b6830eda3c285643.pdf#page=172) gives ер as йер, so Zamanalif §33 gives Ye. Keep plain g in Yergobäkneñ. Ерлан is a personal name in 7,546. The verb ерлана keeps yı in 6,742. Both Сюняев occurrences match [row 4](../review-1-5/judgment.md#L228), and Саляева parallels Беляева and Миляева at 397 and 5,346.
- The ambassador’s Ку in 7,770 differs from the native verb fragment ку at 1,225. Keep the printed single у in Ku, single л in Baluku and кс in Yandeks. The initial Ya readings for Ястребилов and Яшина rely on the written surnames. Their individual pronunciations were not independently verified.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5160 · 5](../batch-6/findings.tsv#L22) | sent_005461 | `Гейне` | `Xeyne` | `Geyne` | Дөньяга Гете һәм Лессингны, Гейне һәм Бетховенны, Гегель һәм Марксны биргән ил хәзер штык һәм дар агачлары |
| [5258 · 38](../batch-6/findings.tsv#L38) | sent_005560 | `Енукидзе` | `Yınukidze` | `Yenukidze` | я Үзәк Башкарма комитеты председателе М.И.Калинин һәм ВЦИК секретаре А.С.Енукидзе тарафыннан кул куела. |
| [5305 · 10](../batch-6/findings.tsv#L43) | sent_005608 | `Ястребилов` | `Yästrebilov` | `Yastrebilov` | Шул ук вакытта трест управляющийлары һәм төзелеш начальниклары Халецкий, Ястребилов, Шикторов, Друскис иптәшләрне үзләрендә булган инструменттан вакытлы рәв |
| [6237 · 13](../batch-7/findings.tsv#L33) | sent_006549 | `Ергобәкнең` | `Yırğobäkneñ` | `Yergobäkneñ` | әдибе, биредәге Тюркология институтының (факультетының) директоры Күлбәк Ергобәкнең тууына 63 ел (Мөхәммәд пәйгамбәр яше) тулу, гыйльми-әдәби-иҗтимагый эшчә |
| [6902 · 16](../batch-7/findings.tsv#L100) | sent_007226 | `Сюняев` | `Syunyaev` | `Syunyayev` | әннәр Академиясе академигы, Астрофизика институты директоры, профессор Р.Сюняев һәм профессор Н.Сәхибуллин 3-7 сентябрьдә астрофизика буенча халыкара фә |
| [7546 · 31](../batch-8/findings.tsv#L70) | sent_007881 | `Ерлан` | `Yırlan` | `Yerlan` | митетлары рәисләре, Казахстан Республикасының Казандагы Генераль консулы Ерлан Искаков, РФ Тышкы эшләр министрлыгының Казандагы вәкиле Радик Вахитов ка |
| [7770 · 14](../batch-8/findings.tsv#L98) | sent_008109 | `Ку` | `Qu` | `Ku` | министры Иден, АКШның Англиядәге илчесе Уайнант, Кытай илчесе Веллингтон Ку, Франция милли комитеты вәкиле Массильи, Чехословакия хөкүмәте вәкиле Ло |
| [7911 · 27](../batch-8/findings.tsv#L112) | sent_008251 | `Саляева` | `Salyaeva` | `Salyayeva` | шалар Рузаевка районы Татар Пешләсе мәктәбе укытучысы Сания Спартак кызы Саляева белән Ләмберә районы Пензятка мәктәбе укытучысы Рауза Мокаддәс кызы Юмае |
| [8219 · 8](../batch-9/findings.tsv#L16) | sent_008566 | `Нугаев` | `Nugayev` | `Nuğayev` | Тантаналы чарада Көнбатыш Казахстан өлкәсе хакиме Нурлан Нугаев җитәкчелегендәге Казахстан делегациясе, Казахстан республикасының Россия |
| [8683 · 15](../batch-9/findings.tsv#L76) | sent_009032 | `Яндекс` | `Yändeks` | `Yandeks` | ту өчен файдаланган коммерцияле оешмалар да юк түгел. Microsoft, Билайн, Яндекс, ВКонтакте һ.б. зур компанияләр инде күптән татар телен үстерү һәм шул р |
| [8968 · 24](../batch-9/findings.tsv#L99) | sent_009318 | `Балуку` | `Baluqu` | `Baluku` | ең Беренче урынбасары һәм милли оборона министры генерал-лейтенант Бекир Балуку, Албания Халык Республикасының Мәскәүдәге илчесе Бехар Штюла; |
| [9060 · 12](../batch-10/findings.tsv#L9) | sent_009410 | `Яшина` | `Yäşina` | `Yaşina` | өзелеш комплексы башлыгы В. Чирковский, участок башлыклары Н. Вәлиев, Н. Яшина, С. Коронов, Е. Стрелков һәм башкалар беренче казыкны каккан көннән башл |
| [9507 · 29](../batch-10/findings.tsv#L67) | sent_009864 | `Сюняев` | `Syunyaev` | `Syunyayev` | ксуди, Муса Җәлил, Рудольф Нуриев, Роальд Сәгъдиев, Абдулла Аббас, Рәшит Сюняев, Ирек Мөхәммәтов, София Гобәйдуллина кебек күренекле шәхесләр бар. |

<a id="c15"></a>

## C15 · Identified readings of omitted ё

**[Applied in SQLite](C15-applied.json).** [All 25 changes and 16 unchanged comparisons](C15-comparison.tsv) include 15 ledger findings and ten additional occurrences. The [card’s omitted ё decision](../../../DATASET_CARD.md#L993) uses yo under PDF §33 and o after ч by analogy with §36. The evidence identifies the reading. All printed Cyrillic, initials and suffixes remain intact.

- The scholar [Дмитрий Лихачёв](https://www.herzen.spb.ru/about/about_uni/history/outstanding-names/likhachyev-dmitriy-sergeevich/) at 5,099 and the Moscow car plant’s namesake [Иван Лихачёв](https://old.bigenc.ru/domestic_history/text/2148357) at 11,639 independently support Lixaçov.
- [The theatre listing](https://grdtrm.ru/tribunal) gives А. Макаёнок for Трибунал. The export prints Д. Preserve D. and change only Makayenok to Makayonok in 5,320.
- [Будённый](https://www.prlib.ru/node/683474) occurs as the commander’s surname or in commemorative names. The eight further rows are 10,742, 14,349, 17,254, 19,294, 19,472, 21,161, 21,381 and 21,662. Row 14,349 already has Waxitov in SQLite from C13.
- At 7,651, Фоменко and Бушков point to the same В. Н. Демин as 4,544. Keep Demin for the farm director at 3,005 because his pronunciation is unverified.
- The [editor П. П. Глезденёв](https://xn--80aaajllkisg9bu3m.xn--p1ai/pervoj-gazete-na-marijskom-yazyke-100-let/) appears in the dative at 8,597 and in the nominative at 19,809. Compare 2,015. Retain the dative -qa.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5099 · 9](../batch-6/findings.tsv#L14) | sent_005398 | `Лихачев` | `Lixaçev` | `Lixaçov` | Өйрәнү барышында рус әдәбияты белеменнән М. Бахтин, Д. Лихачев, А. Эсалнек, В. Хализев, Н. Лейдерман; татар әдәбиятыннан И. Нуруллин, Ф |
| [5320 · 28](../batch-6/findings.tsv#L45) | sent_005624 | `Макаенок` | `Makayenok` | `Makayonok` | дүрт кияү» (Т.Миңнуллин), «Хаҗи әфәнде өйләнә» (Ш.Камал), «Трибунал» (Д.Макаенок), «Сөюләрең хак булса» (Х.Вахит), «Барабанчы кыз» (А.Салынский) пьесалар |
| [5604 · 7](../batch-6/findings.tsv#L69) | sent_005909 | `Озерный` | `Ozernıy` | `Ozyornıy` | Биектау муниципаль районындагы Семиозерка авыл җирлегенең Озерный торак пунктында күлне чистарту буенча хезмәтләргә бүленеп бирелгән бюдже |
| [5815 · 18](../batch-6/findings.tsv#L92) | sent_006122 | `керлинг` | `kerling` | `kyorling` | , саңгырау затлар өчен спорт төрләре буенча бүлекләр эшли (ирекле көрәш, керлинг, йөзү, җиңел атлетика); ТХА зарарланган затлар (академик ишү, бочча, йөз |
| [6218 · 7](../batch-7/findings.tsv#L32) | sent_006530 | `Юкачева` | `Yukaçeva` | `Yukaçova` | Питрәч районы дөньяга Айдар Хафизов, Раушания Юкачева, Фердинант Хафиз, Камил Кәримов, Ренат Әюпов, Луиза Янсуар, Зөфәр Хәйрет |
| [6559 · 10](../batch-7/findings.tsv#L61) | sent_006877 | `Толкачев` | `Tolkaçev` | `Tolkaçov` | да, Башкортостан Республикасы Дәүләт Җыелышы - Корылтае Рәисе Константин Толкачев билгеләп үткәнчә, регионнарда законнарны корректировкалау процессы, Конс |
| [6811 · 41](../batch-7/findings.tsv#L90) | sent_007133 | `Щербачев` | `Şçerbaçev` | `Şçerbaçov` | . Александров, С. Н. Василенко, С. С. Прокофьев, Ю. А. Шапорин һәм В. В. Щербачев Хезмәт Кызыл Байрагы ордены белән бүләкләнделәр. |
| [7439 · 9](../batch-8/findings.tsv#L61) | sent_007772 | `Буденный` | `Budennıy` | `Budyonnıy` | да», Куйбышев исемендәге, «Кызыл йолдыз», Крупская исемендәге, «Победа», Буденный исемендәге, «Яңа тормыш», Ворошилов исемендәге, «КИМ», М. Горький исемен |
| [7651 · 35](../batch-8/findings.tsv#L77) | sent_007986 | `Демин` | `Demin` | `Dyomin` | белән А. Фоменконы һәм хәтта Русия тарихына ачыклык кертергә омтылган В. Демин, А. Бушковны, һәм хәтта Ю. Каныгинны һ. б. бабаларыбызга уңай карашлы га |
| [7667 · 24](../batch-8/findings.tsv#L84) | sent_008003 | `Толкачев` | `Tolkaçev` | `Tolkaçov` | Дәүләт Советы Рәисе Фәрит Мөхәммәтшин, БР Дәүләт Җыены рәисе Константин Толкачев, БР яшьләр сәясәте һәм спорт министры Андрей Иванюта һәм Уфа хакимияте б |
| [8233 · 18](../batch-9/findings.tsv#L25) | sent_008580 | `Буденный` | `Budennıy` | `Budyonnıy` | ә ашлык тапшыру буенча билгеләнгән графикны үгәмәгәнлеге өчен ВКП(б) ның Буденный райкомының беренче секретаре иптәш И. З. Әхметовка навид бирергә һәм әгә |
| [8597 · 9](../batch-9/findings.tsv#L65) | sent_008945 | `Глезденевка` | `Glezdenevqa` | `Glezdenyovqa` | Шул ук вакытта нашир һәм мөхәррир П. П. Глезденевка газета сәхифәләрендә даими рәвештә гигиена, авыл хуҗалыгы, кооперация мә |
| [8605 · 19](../batch-9/findings.tsv#L67) | sent_008953 | `Чекмарев` | `Çekmarev` | `Çekmaryov` | әният хезмәткәре, М.Өметбаев, М.Гафури, З.Биишева, Ф.Кәрим, Р.Гарипов, С.Чекмарев исемендәге премияләр лауреаты Ирек Киньябулатовның бу китабына төрле елл |
| [8896 · 1](../batch-9/findings.tsv#L95) | sent_009246 | `Буденный` | `Budennıy` | `Budyonnıy` | Буденный исемендәге станица колхозчы казакларының бердәм рәвештә кабул иткән резо |
| [9486 · 23](../batch-10/findings.tsv#L65) | sent_009843 | `Моченов` | `Moçenov` | `Moçonov` | әгъзалары: Рамил Хәйретдинов (Казан), Радик Салихов (Казан), Константин Моченов (Химки), Галина Русанова (Мәскәү), Кирилл Переходенко (Конаково)шөгыльлә |

<a id="c16"></a>

## C16 · Units, formulas, scientific labels and list letters

**[Applied in SQLite](C16-applied.json).** [All 30 changes in 22 pairs and 22 unchanged comparisons](C16-comparison.tsv) include 16 ledger findings and 14 extra occurrences. The comparison records show SQLite token indices for every proposed change. Some unchanged labels and formula elements are outside the annotated token spans.

- Use the [dataset symbol convention](../../../DATASET_CARD.md#L396) for the hepatitis label C, the pixel unit px and scientific variables. The [parallel production example](https://www.marxists.org/archive/lenin/works/1893/market/05.htm) establishes 2 b and 2 c at 5,965. The [capital example](https://www.marxists.org/archive/lenin/works/1893/market/02.htm) establishes 400 c at 7,558.
- In addition to 6,957 and 9,451, use y three times in the polynomial at 11,556, once for the dependent variable at 12,405 and three times in the equations at 20,334. The [height diagram](https://studfile.net/preview/22052623/page%3A5/) supports H at 1,196, missed in batch 2. At 8,989, [pump curves use H for head and Q for flow](https://www.ksb.com/en-global/centrifugal-pump-lexicon/article/characteristic-curve-1117926).
- The abbreviation of сәгать retains ğ under PDF §§90–91 and the [card](../../../DATASET_CARD.md#L100). Extra rows are 17,823, 20,611, 20,834, 22,668 and 24,945. At 20,834 the first token should read säğ.tän and the second already reads säğ.qadär. At 8,230 only the denominator is in scope. МкВ and Бк remain separate questions.
- Subparagraph references take e at 8,461, 8,688 and 27,967 by analogy with headings. Row 26,789 already uses e for both reference and heading. The unrelated list letter с at 8,461 keeps s.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5777 · 34](../batch-6/findings.tsv#L87) | sent_006084 | `С` | `S` | `C` | н төшереп калдырырга; «01 2 02 00000 «Кешедә иммунодефицит вирусы, В һәм С гепатитлары белән йогышланган затларга медицина ярдәме күрсәтүне камиллә |
| [5965 · 44](../batch-6/findings.tsv#L110) | sent_006274 | `в` | `v` | `b` | тан (игенчелектән - а промышленностеннан) һәм 4 не ялланган хезмәттән (2 в яки 2 с производствосыннан) ала. |
| [5965 · 46](../batch-6/findings.tsv#L111) | sent_006274 | `с` | `s` | `c` | нчелектән - а промышленностеннан) һәм 4 не ялланган хезмәттән (2 в яки 2 с производствосыннан) ала. |
| [6957 · 2](../batch-7/findings.tsv#L104) | sent_007282 | `у` | `u` | `y` | Әгәр у = f(x) функциясенең графигы бирелсә, аны график ысул белән бирелгән дилә |
| [6957 · 14](../batch-7/findings.tsv#L105) | sent_007282 | `у` | `u` | `y` | f(x) функциясенең графигы бирелсә, аны график ысул белән бирелгән диләр. у = f(x) функциясенең графигы дип Оху яссылыгындагы х абсциссасы аргументн |
| [6957 · 20](../batch-7/findings.tsv#L106) | sent_007282 | `Оху` | `Oxu` | `Oxy` | аны график ысул белән бирелгән диләр. у = f(x) функциясенең графигы дип Оху яссылыгындагы х абсциссасы аргументның кыйммәтенә, ә у ординатасы функци |
| [6957 · 27](../batch-7/findings.tsv#L107) | sent_007282 | `у` | `u` | `y` | нең графигы дип Оху яссылыгындагы х абсциссасы аргументның кыйммәтенә, ә у ординатасы функциянең тиңдәш кыйммәтенә туры килгән нокталардан торган җ |
| [7167 · 41](../batch-8/findings.tsv#L21) | sent_007493 | `сәг` | `säg` | `säğ` | сслар өчен 2012/2013 нче уку елы планында бу предметны өйрәнүгә атнага 3 сәг.исәбеннән 35 атна каралган.Шунлыктан бу предметны өйрәнү буенча планда ү |
| [7558 · 4](../batch-8/findings.tsv#L72) | sent_007893 | `с` | `s` | `c` | Өстәмә даими капитал (400 с) І продуктының үзендә бар (аның натураль формасы - җитештерү средстволар |
| [8230 · 15](../batch-9/findings.tsv#L23) | sent_008577 | `сәг` | `säg` | `säğ` | т дозасы егәрлеге ачык җирдә рөхсәт ителгән дозаның егәрлегеннән 0,3 МкВ/сәг. артмаска тиеш, ә эксплуатацияләнә торган биналарның һавасында радонның |
| [8361 · 30](../batch-9/findings.tsv#L40) | sent_008708 | `рх` | `rx` | `px` | :3 өчен 480x360, 16:9 өчен 480x272 минималь чишүле видеороликны ала, 240 рх (пиксельдан) түбән түгел, ориентациясе – горизонталь. |
| [8461 · 38](../batch-9/findings.tsv#L54) | sent_008808 | `е` | `yı` | `e` | нктының “а”, “б”, “г” һәм “д” пунктчаларында һәм 3 пунктының “б” – “г”, “е” – “м”, “р”, “с” һәм “ф” пунктчаларында күрсәтелгән документларны (алар |
| [8688 · 9](../batch-9/findings.tsv#L77) | sent_009037 | `е` | `yı` | `e` | Шушы Нигезләмәнең 3.1 пунктының “б” подпунктының бишенче абзацында һәм «е» подпунктында күрсәтелгән белдерүнамә Министрлыктагы кадрлар хезмәтенең |
| [8989 · 25](../batch-9/findings.tsv#L101) | sent_009339 | `Н` | `N` | `H` | итә һәм бу очракта челтәрнең характеристикасы насос характеристикасыннан Н югарырак уза (челтәрнең кирәкле этеме насос этеменнән зуррак була), нәти |
| [9451 · 20](../batch-10/findings.tsv#L59) | sent_009808 | `у` | `u` | `y` | ы өйрәнегез (х күчәрендә — организмның температурасы ($C^{\circ}$ларда), у күчәрендә — химик реакциянең чагыштырмача тизлеге (шартлы берәмлекләрдә) |
| [9926 · 3](../batch-10/findings.tsv#L115) | sent_010288 | `сәг` | `säg` | `säğ` | 2019 елның 15 октябренә 10 сәг 00 минутка Урсак урманчылыгы посёлогы, Камал ур, 17 йорт адресы буенча у |

<a id="c17"></a>

## C17 · Personal initials, abbreviations and mixed scripts

**[Applied in SQLite and conversion code](C17-applied.json).** [All 53 changes in 47 pairs and 29 unchanged comparisons](C17-comparison.tsv) cover 18 ledger items and 35 supplemental occurrences. Six proposed changes are in text between annotated tokens. Row 4,615 stores В.Г.Тимирясов as one token. All corrections concern only the specified Latin output spans. Apply the [card’s mixed-script convention](../../../DATASET_CARD.md#L1007) only where the context establishes what the original letters represent.

- Use MTS in eight tractor station references, SSSR in ten references to the USSR, TASSR in three Tatar ASSR references and TASSRda in 21,124. The spelling of the broadcaster is [TNV](../../../DATASET_CARD.md#L829). The publisher identifies [ЯД](https://www.jw.org/tt/китапханә/изге-язмалар/nwt/кушымта-ә/) as Яңа дөнья, giving YD under the [Tatar initials rule](../../../DATASET_CARD.md#L353).
- The [composer of Раушаниям](https://100tatar.ru/60tat) and [the sculptor](https://tatarica.org/tat/razdely/kultura/iskusstvo/izobrazitelnoe-iskusstvo-i-dpi/personalii/malikov-vasil-malik-uly) take W. Keep V for [Скобеев](https://tatarica.org/ru/razdely/kultura/iskusstvo/izobrazitelnoe-iskusstvo-i-dpi/personalii/skobeev-valerij-nikolaevich). At 3,317, 4,615, 6,007 and 8,546, the [founder’s identity](https://ieml.ru/about/obshchaya-informatsiya/osnovatel-kiu-ieup.php) and the expanded Виталий Гайнулла улы in 24,799 support V.Ğ.
- At 7,351 [the parallel list](https://tatkniga.ru/upload/oldbook/pdf/2866.pdf#page=119) confirms Комаров В. И., Красильников Д. Н. and Тюкенеев Н. Н. The full given name behind Комаров’s В. is unverified. V is the likely reading in this list. At 8,200 the [bibliography](https://bspu.ru/tpl/sveden/files/education/RPD/PP/pp_44.03.05_po_tyal_aya_fgos3%2B%2B.pdf#page=56) supports S in Ф. C. Вәлеева but the person’s exact identity is uncertain. Compare 3,193. The authors in 11,837, 15,098 and 29,450 have matching Cyrillic initials elsewhere.
- Use Co in the [company name](https://ietdview-online.rohde-schwarz.com/content/legal-notice/), RF XTFA between the two matching affiliations, T/s twice in table headings and s. for the Russian page abbreviation. Use häm for the four conjunctions, här for both determiners and Sovet for mixed Cовет.
- **Outside the proposal.** Row 463 (sent_000563) contains damaged publishing credits including P B Сабирҗанов, C *H Нуриева and C H Гали муллина. The baseline reproduces those Latin initials. Their identities and the intended segmentation remain unclear. Defer the whole credit line for separate source review.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5406 · 14](../batch-6/findings.tsv#L53) | sent_005710 | `MTC` | `MTC` | `MTS` | кларының, механикларның һәм хәтта тәҗрибәле тракторчыларның бер өлешенең MTC усадьбаларында торулары, ә трактор бригадаларының һәм тәҗрибәләре аз бул |
| [5428 · 32](../batch-6/findings.tsv#L56) | sent_005732 | `В` | `V` | `W` | д; композиторлар: М.Яруллин, Р.Абдуллин; Рәссам-скульпторлар: В.Скобеев, В.Маликов; артист Н.Дунаев һ.б.) |
| [5685 · 1](../batch-6/findings.tsv#L77) | sent_005991 | `THB` | `THB` | `TNV` | - "THB"да реклама роликлары урнаштыру, "Питрау" буклеты һәм программасы ясау, к |
| [5759 · 54](../batch-6/findings.tsv#L86) | sent_006065 | `ЯД` | `YAD` | `YD` | мый кала, *әмма аларның барысы өчен дә вакыт һәм очрак*» (Вәгазьче 9:11, ЯД). |
| [6007 · 13](../batch-7/findings.tsv#L2) | sent_006316 | `Г` | `G` | `Ğ` | лгечләр әзерләүгә өлеш кертүләре һәм нәтиҗәле фәнни эшчәнлекләре өчен «В.Г. Тимирясов исемендәге Казан инновация университеты (Икътисад, идарә һәм |
| [7351 · 10](../batch-8/findings.tsv#L47) | sent_007682 | `B` | `B` | `V` | Капитонов И. K. (Кайбыч районының Хуҗа Хәсән авылы); Комаров B. И. (Менделеевск районының Иске Гришкино авылы); Красильников Д. H. (Зәй |
| [7351 · 19](../batch-8/findings.tsv#L48) | sent_007682 | `H` | `H` | `N` | маров B. И. (Менделеевск районының Иске Гришкино авылы); Красильников Д. H. (Зәй районының Урта Пәнәче авылы); Краснов П. Ф. (Балык Бистәсе районын |
| [7351 · 43](../batch-8/findings.tsv#L49) | sent_007682 | `H` | `H` | `N` | ы); Максимова В. П. (Актаныш районының Киров исемендәге бистә); Тюкенеев H. H. (Чиләбе өлкәсенең Нагайбәк районы). |
| [7351 · 44](../batch-8/findings.tsv#L50) | sent_007682 | `H` | `H` | `N` | Максимова В. П. (Актаныш районының Киров исемендәге бистә); Тюкенеев H. H. (Чиләбе өлкәсенең Нагайбәк районы). |
| [8039 · 13](../batch-9/findings.tsv#L7) | sent_008382 | `Со` | `So` | `Co` | й кластер» коммерцияле булмаган партнерлыгы, РФдәге «Rohde&Schwarz Gmbh, Со&KG» Вәкиллеге, НПО «Андроидная техника» фәнни-сәнәгать оешмасы житәкчелә |
| [8200 · 32](../batch-9/findings.tsv#L15) | sent_008546 | `C` | `C` | `S` | әлекләр кызыксыну уятмый калмас. Педагогика фәннәре кандидаты, доцент Ф. C. Вәлеева истәлекләренә һәм аңарда сакланган кайбер документларга таянып, |
| [8409 · 33](../batch-9/findings.tsv#L48) | sent_008756 | `ΡΦ` | `ΡΦ` | `RF` | әбәтләр институтының тарих бүлеге профессоры, Әфганстан сугышы ветераны, ΡΦ ΧΤΦΑ ТТБ академигы А.А.Борһанов; КФУ профессоры, РФ ХТФА ТТБ академигы Р |
| [8409 · 34](../batch-9/findings.tsv#L49) | sent_008756 | `ΧΤΦΑ` | `ΧΤΦΑ` | `XTFA` | тләр институтының тарих бүлеге профессоры, Әфганстан сугышы ветераны, ΡΦ ΧΤΦΑ ТТБ академигы А.А.Борһанов; КФУ профессоры, РФ ХТФА ТТБ академигы Р.В.Шә |
| [8738 · 11](../batch-9/findings.tsv#L85) | sent_009088 | `MTC` | `MTC` | `MTS` | ында подписка үткәрү һәм взнослар җыю өчен билгеләнгән уполномоченныйлар MTC бухгалтериясеннән форма № 1-а подписной лист бланкалары, форма № 55 обли |
| [8824 · 26](../batch-9/findings.tsv#L92) | sent_009174 | `c` | `c` | `s` | анда актыккы балл күрсәтелә, ул түбәндәге критерияләр буенча чыгарыла: T/c Криетрияләр Бәя 1 Рәсмиләштерүнең билгеләнгән таләпләрен туры килә 0-1 б |
| [9178 · 25](../batch-10/findings.tsv#L33) | sent_009531 | `TACCP` | `TACCP` | `TASSR` | ев, Афанасьева, Буа район советы башкарма комитеты председателе Салахов, TACCP мәгариф халык комиссары Контюков, фронтовик депутат Салахов, һ. б. иптәш |
| [9188 · 17](../batch-10/findings.tsv#L34) | sent_009541 | `CCCP` | `CCCP` | `SSSR` | Норвегиягә ташыла торган йөкләр, шулай ук шул ук өлкә аркылы Норвегиядән CCCP га ташыла торган йөкләр, транзитны тәртипкә салу өчен кирәк булган контр |
| [9838 · 36](../batch-10/findings.tsv#L105) | sent_010200 | `həm` | `həm` | `häm` | исемгә мөхтаҗ булган) очракта тартымсыз конструкция мөмкин түгел [Öztürk həm Taylan, 2016, б. 90–92]. |

<a id="c18"></a>

## C18 · Source text, numbers and mistaken letters

**[Applied in SQLite and conversion code](C18-applied.json).** [Occurrence list with both approved texts, evidence and SQLite indices](C18-comparison.tsv). Applied 26 changes in 25 pairs. The 13 C18 occurrences appear below. The list also includes [S01 row 5,699](source-review.md#s01) and 12 additional corrections, including 22,839.

- **Latin only, nine occurrences.** Follow [C17](#c17) and the [mixed-script decision](../../../DATASET_CARD.md#L1007). Read the lookalikes as сабырлык, сүз, һәр, МИЛЛИ, су and ВӘ. Retain the original source glyphs. Compare 2,360, 7,792 and 15,643 for су and C17 row 25,983 for һәр.
- **Both sides, 17 occurrences.** Follow the [paired repair precedent](../../../DATASET_CARD.md#L1009). Nine addresses require digit 3. Preserve the case of the following letter. Restore school number 6 and three joined ordinals 6нчы. Split барГиде into бар иде. Restore Нәҗип and the initial З in two Рәмиев forms. At 7,197 the original finding is indexed on the surname. The comparison file includes the preceding digit and period in the span. Only the digit changes. All unrelated text stays as reviewed.
- **Row 22,839.** The user explicitly approved 6нчы кушымтасының → 6nçı quşımtasınıñ. The appendix number remains an editorial reading. The parallel at 20,770 supports the two references to article 8, paragraph 3 only.

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5969 · 6](../batch-6/findings.tsv#L113) | sent_006278 | `cабырлык` | `cabırlıq` | `sabırlıq` | Шәфкатьлелек, мәрхәмәтлелек, киң күңеллелек, юмартлык, cабырлык, итагатьлелек һәм башка матур төшенчәләрне дә үз эченә алучы, бик киң мә |
| [5969 · 19](../batch-6/findings.tsv#L114) | sent_006278 | `cүз` | `cüz` | `süz` | тьлелек һәм башка матур төшенчәләрне дә үз эченә алучы, бик киң мәгънәле cүз ул. Без игелекле эшләрне аеруча күп башкарырга, якыннарыбыз белән күбрәк |
| [6187 · 18](../batch-7/findings.tsv#L23) | sent_006499 | `һəp` | `həp` | `här` | мез Гыйззәтуллага вә һәм дә Мәймүнә кардәшкә вә һәм Гыйльмениса балдызга һəp дүртәүләребездән әс-сәламе галәйкем вә рәхмәтуллаһи вә бәрәкәтүһү дидек |
| [6321 · 11](../batch-7/findings.tsv#L39) | sent_006633 | `ΜΗΛΛΗ` | `ΜΗΛΛΗ` | `MİLLİ` | әренең үтерелүе-Хаммаршельдның җинаять эшләренең төгәлләнүе ул. Конгоның ΜΗΛΛΗ герое Патрис Лумумбаның һәм аның көрәштәшләренең ерткычларча үтерелүенә |
| [6540 · 9](../batch-7/findings.tsv#L60) | sent_006858 | `ЗА` | `ZA` | `3A` | 022 елның 4 ноябрендә 16 сәгать 00 минутка Киекле авылы, Заречная урамы, ЗА адресы буенча урнашкан Киекле авылы Күпфункцияле үзәге бинасында Татарст |
| [6691 · 11](../batch-7/findings.tsv#L75) | sent_007010 | `cy` | `cy` | `su` | үләүдән азат итү: авыл хуҗалыгы билгеләнешендәге җирләр, янгын деполары, cy башнялары, скважиналар, канализация-насос станцияләре, чистарту корылмал |
| [6736 · 24](../batch-7/findings.tsv#L83) | sent_007057 | `барГиде` | `barGide` | `bar ide` | ең Җирне кыйнавы: «Оятсыз, шәрә калдың»; Җирнең әкрен җавабы: «Киемнәрем барГиде, Бар иде - алтын иде -Кешеләргә тараттым; Күрмисеңме, минем өстә, Минем |
| [6789 · 9](../batch-7/findings.tsv#L88) | sent_007111 | `б` | `b` | `6` | Дизайнерлык сәнгате өлкәсендә уңышлы эшчәнлеге өчен Чаллы шәһәренең «б номерлы «Да-Да» балалар сәнгать мәктәбе» (архитектура-дизайнерлык юнәлеш |
| [7101 · 39](../batch-8/findings.tsv#L15) | sent_007427 | `бнчы` | `bnçı` | `6nçı` | ә түбәндәге эчтәлекле үзгәрешләр кертергә: — 8 нче статьяның 3 нче пункт бнчы авбзацында. |
| [7197 · 37](../batch-8/findings.tsv#L28) | sent_007523 | `Рәмиев` | `Rämiev` | `Z.Rämiev` | иятына бәрәкәтле ярдәм күрсәтәләр, киңәшләре белән (Ә.Мидхәт әфәнденең 3.Рәмиев, Ф.Кәрими, Р.Фәхретдиннәр белән бәйләнешләре) бу яңару ориентирларын ачы |
| [7302 · 5](../batch-8/findings.tsv#L41) | sent_007632 | `BƏ` | `BƏ` | `WÄ` | Бер-беренә тәрбия җәһәтенчә канәгатьләнерлек, BƏ бер-берен ошаткан егет белән кызның никахларына фәкать фәкыйрьлеген сәбә |
| [7451 · 9](../batch-8/findings.tsv#L63) | sent_007784 | `За` | `Za` | `3a` | карарны “Глазово авыл җирлеге” территориясендәге Урняк-Кумяк, Школьная, За, Глазово, Заречная, 13, Петропавловка, Горький, 19аадреслары буенча урна |
| [7735 · 27](../batch-8/findings.tsv#L94) | sent_008073 | `Нәҗмп` | `Näcmp` | `Näcip` | рмиясендә хезмәт итә, югары артиллерия мәктәбен тәмамлый.Шуннан соң гына Нәҗмп Асанбаев Башкортстан Язучылар берлегенең махсус юллавы буенча демобилиза |

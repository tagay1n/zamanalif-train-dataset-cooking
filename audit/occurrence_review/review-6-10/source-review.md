# Source and layout questions for batches 6–10

[Review order](README.md) · [Five-batch summary](../batches-6-10.md)

The row and word links open the original findings, including contexts in both scripts and evidence. A blank proposal is shown as an em dash. S01 row 5,699 was resolved in [C18](C18-applied.json). S04 row 7,426 words 27 and 29 were resolved in [J17](J17-applied.json). [S08](S08-applied.json) resolved the last eight findings.

<a id="s01"></a>

## S01 · Letters in place of digits, page references and identifiers

**[Applied cases 1–10 in SQLite](S01-applied.json).** Ten paired repairs in nine sentences. Retained all three findings in cases 11 and 12. [Current spans and supporting evidence](S01-comparison.tsv) include the already resolved address at row 5,699 and two additional folio labels. The original findings below use nearby word anchors where digits were outside word counts. For row 5,557 the page reference follows the final annotated token. The changes follow the [paired source repair decision](../../../DATASET_CARD.md#script-confusion-and-source-repairs). The training export is unchanged.

| Case | Row | Source and Latin proposal | Evidence |
|---|---:|---|---|
| 1 | 5007 | КИСС → КПСС, KİSS → KPSS | Row 18483 names Ваһапов among the КПСС district secretaries and also mentions Насыйбуллин. See §88 and [the КПСС entry](../../../DATASET_CARD.md#abbreviations-units-and-symbols). |
| 2 | 5088 | 3.Явгильдина → З.Явгильдина, 3.Yawgildina → Z.Yawgildina | [KFU](https://kpfu.ru/portal/docs/F1874480911/Osnovnye.podrazdeleniya.16.01.pdf#page=10) identifies the school head as Зилия Мухтаровна. Compare 10080. See §§34, 76. |
| 3 | 8223 | Ф. и. 0. → Ф. и. о., F. i. 0. → F. i. o. | The ФЛ field repeats the ИП field with a lowercase о. Only the zero changes. |
| 4 | 8285 | Восток-б → Восток-6, Vostok-b → Vostok-6 | [Roscosmos](https://kns.roscosmos.ru/media/files/books/nasi.pobedi.v.kosmose.pdf#page=182) confirms the earlier reference in this sentence to Tereshkova’s spacecraft. |
| 5 | 8556 | ЗК26 → 3К26, ZK26 → 3K26 | The [library catalogue](https://tlibrary.qyzpu.edu.kz/lib/?e_kls=%D0%92.+%D0%98.+%D0%9B%D0%B5%D0%BD%D0%B8%D0%BD&e_viewdb=EK) lists Lenin’s biographical chronicle under 3К26. |
| 6 | 8702 | Знче → 3нче, Znçe → 3nçe | The quoted passage matches [al-Maida 5:3](https://corpus.quran.com/translation.jsp?chapter=5&verse=3). Preserve the suffix. |
| 7 | 5007 | Ф. 3. → Ф. З., F. 3. → F. Z. | Likely second initial after Кәримов, as in the earlier И. 3. repair. The patronymic is unconfirmed. See §§34, 76. |
| 8 | 5511 | 1Юртыш → Юртыш, 1Yurtış → Yurtış | [Local history](https://nsportal.ru/shkola/rodnoy-yazyk-i-literatura/library/2016/09/29/tugan-tobgemnen-bay-tarihy) identifies Юртыш МТС. Other stations in this list are unnumbered. The original layout is unverified. |
| 9 | 5557 | 6.49 → б.49, 6.49 → b.49 | Likely a page marker after Казан, 1889. Compare 3394 and 5292. Keep the existing spacing. See §10. |
| 10 | 6110 | 15.36 6. → 15.36 б., 15.36 6. → 15.36 b. | Compare (115.35 б.) in 15840. See §10. Preserve J18’s L. Y. Kertman. The two original editions remain unverified. |
| 11 | 5840 | Keep Jнчерәсем / Jnçeräsem | The figure number and word boundaries are uncertain. |
| 12 | 6187, 6687 | Keep ба / ba, 306 and 226 | The possible folio readings 6а, 30б and 22б need the manuscript. Compare 14а in 16414. |
| 13 | 5699 | Already resolved in C18 | Verified 3а / 3a in the current pair. No further action. |

**Original 14 ledger occurrences**

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5007 · 44](../batch-6/findings.tsv#L2) | sent_005305 | `КИСС` | `KİSS` | — | ильченко В. П. (Кальдураз тимер юл станциясе начальнигы), Ваһапов Ф. Н. (КИСС райкомы секретаре), Кәримов Ф. 3. |
| [5007 · 48](../batch-6/findings.tsv#L3) | sent_005305 | `Ф` | `F` | — | л станциясе начальнигы), Ваһапов Ф. Н. (КИСС райкомы секретаре), Кәримов Ф. 3. |
| [5088 · 14](../batch-6/findings.tsv#L11) | sent_005387 | `Явгильдина` | `Yawgildina` | — | оры Р.Жамалетдинов, С.Сәйдәшев исемендәге Югары сәнгать мәктәбе мөдире 3.Явгильдина, сынлы сәнгать һәм дизайн кафедрасы мөдире Р.Сәлахов, Кукмара районыннан |
| [5511 · 18](../batch-6/findings.tsv#L63) | sent_005816 | `Юртыш` | `Yurtış` | — | йн беләп 942 гектар, Дөбьяз МТСы комбайнчысы питаш Абдуллин 634 гектар, 1Юртыш МТСы ком-байнчысы иптәш Гайнуллин 621 гектар, Чал-лы МТСы комбайнчысы ип |
| [5557 · 37](../batch-6/findings.tsv#L65) | sent_005862 | `Казан` | `Qazan` | — | арасына рус культурасы белән ассимиляцияләүче православиене таратабыз" (Казан, 1889, 6.49). |
| [5699 · 32](../batch-6/findings.tsv#L79) | sent_006005 | `За` | `Za` | `3a` | рт; Алешкин-Саплык авыл җирлегенең административ бинасы, Школьная урамы, За йорт Алешкин-Саплык авыл җирлегенең рәсми сайтында һәм Татарстан Республ |
| [5840 · 15](../batch-6/findings.tsv#L95) | sent_006147 | `Jнчерәсем` | `Jnçeräsem` | — | перпендикуляр яссылыктан аска юнәлтелгән булса, бу *уңай почмак* була *(Jнчерәсем);* әгәр алгы өслек кисү яссылыгына перпендикуляр булса, ул нольгә тигез |
| [6110 · 41](../batch-7/findings.tsv#L10) | sent_006422 | `аерыла` | `ayırıla` | — | тракцияләү өлкәсенә карый һәм гомуми процесстан аналитик алым белән генә аерыла (15.36 6.). |
| [6187 · 1](../batch-7/findings.tsv#L22) | sent_006499 | `ба` | `ba` | `6a` | *// (ба кәгазь)* Сез ки сөекле газиз кардәшемез Гыйззәтуллага вә һәм дә Мәймүнә |
| [6687 · 2](../batch-7/findings.tsv#L72) | sent_007006 | `ба` | `ba` | `6a` | Дәфтәрнең ба кәгазендә «Әхмәдулла бине Шәһидулла» һәм 306 кәгазендә карандаш белән ру |
| [8223 · 20](../batch-9/findings.tsv#L21) | sent_008570 | `и` | `i` | `i. o.` | әгълүмат (ЮЛ өчен: тулы исеме һәм ОГРН ЕГРЮЛГА язылу, адрес; ИП өчен: Ф. и. 0., ОГРН ЕГРИПКА язылу, яшәү урыны буенча теркәлү адресы; ФЛ өчен: ф. и |
| [8285 · 28](../batch-9/findings.tsv#L31) | sent_008632 | `Восток-б` | `Vostok-b` | `Vostok-6` | овский һәм Валентина Владимировна Терешкова идарәсендәге „Восток-5" һәм „Восток-б" корабльләре оча. |
| [8556 · 43](../batch-9/findings.tsv#L62) | sent_008903 | `ЗК` | `ZK` | `3K26` | И. Ленинның тормышы һәм эшчәнлеге турындагы әдәбият систематик каталогта ЗК26 дигән бүлектә күрсәтелә). |
| [8702 · 47](../batch-9/findings.tsv#L79) | sent_009051 | `Знче` | `Znçe` | `3nçe` | рдем һәм риза булып Ислам динен сезгә ихтыяр кылдым" ("әл-Маидә" сүрәсе, Знче аять). |

<a id="s02"></a>

## S02 · Formula notation, isolated symbols and damaged punctuation

**[Applied in SQLite and the occurrence approvals](S02-applied.json).** The [comparison file](S02-comparison.tsv) covers 13 corrected findings, four supplemental corrections, one retained finding (һ.б.) and the unchanged comparison in row 4412. All 17 changes in 12 sentences were verified. Twelve spans changed in both scripts and five in Latin alone. Cases 7 and 8 are editorial reconstructions approved for best-effort repair. The original pages remain unverified. The table of original findings below predates these checks.

| Case | Rows | Decision | Evidence |
|---|---|---|---|
| 1 | 7896 | Change б / b to ō on both sides only in рус телендәге б авазыннан. Keep һ.б. / h.b. | The [KFU article, printed p. 32](https://kpfu.ru/docs/F1375845257/05.pdf#page=10) shows a macron over o in the right column, followed by the separate abbreviation. Preserve the phonetic symbol under the [symbol decision](../../../DATASET_CARD.md#script-confusion-and-source-repairs). |
| 2 | 7535 | да1 / da1 → да! / da! and чыксын I / çıqsın I → чыксын! / çıqsın! | The [parallel edition](https://www.livelib.ru/book/9027232/readpart-v-eti-dni-ul-konnerde/~2) confirms both exclamation marks. Remove the space before the last mark. Leave other punctuation outside these spans alone. |
| 3 | 7469 | d Пәйгамбәребездән S → d – Пәйгамбәребездән s. Apply the same two edits around Päyğambärebezdän. | [Шура, p. 126](https://dumrt.ru/netcat_files/multifile/2627/shura18__2___1__0.pdf#page=126) shows raised d, an en dash and raised lowercase s. Preserve the letters in plain text without expanding either honorific. This is a parallel edition. |
| 4 | 8230 | МкВ → мкЗв, MkV → mkZv | The [parallel provision](https://www.consultant.ru/document/cons_doc_LAW_58136/85f7dc8994f991a1132725df3886eeefc605e1b9/) and row 13466 establish the dose-rate unit. Rows 3962 and 13466 agree with [the card](../../../DATASET_CARD.md#L955). Preserve /сәг. and the J18 reading Bk. |
| 5 | 7947 | IK → 1 K in both scripts, tentative | The very low temperature supports the numeral 1. [SI convention](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.330-2019.pdf#page=48) supports the space before K. The original value remains unconfirmed. |
| 6 | 8434, 14363, 16049, 25654, 28756 | Initial isolated е, yı → e. Only the first row is a ledger finding. | These are clipped sentence openings with no clear evidence for yı. Follow [row 4412](../review-1-5/judgment.md#j13) tentatively. In 8296 the preceding title supplies the host for the suffix. No missing text is reconstructed. |
| 7 | 6171 | I2-T2 → 1₂-T₂ on both sides | The matching segment 1-T supplies the endpoints. The [frontal projection convention](https://ksu.edu.kz/files/TB/book/inteh/ump_ng_epifanova_s_v.pdf#page=7) supplies subscript 2. The earlier damaged expression and J17’s P and P2 were left untouched. |
| 8 | 6197 | Ү^щ(Ө,ф) / Ü^şç(Ö,f) → `Y_l^m(θ,φ)` on both sides | The discussion of angular momentum and its projection supports [spherical harmonic notation](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/975fd4e683e9f7452a14daa6327fea2a_lec05_06b_note.pdf#page=18). Degree l and order m are conventional reconstructions. The four symbols comprise a single expression. |

**Original 14 ledger occurrences**

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [6171 · 15](../batch-7/findings.tsv#L19) | sent_006483 | `I` | `I` | — | кы һәм өске өлешенең озынлыгын фронталь проекцияләрдән *(-Р=\\2-Р2; 1-T= I2-T2...) алып* билгелибез; 8) төзегеч очларын кәкре сызык белән узара тот |
| [6197 · 1](../batch-7/findings.tsv#L26) | sent_006509 | `Ү` | `Ü` | `Y` | Ү^щ(Ө,ф) *дулкынча функцияләре белән тасвирланучы электронның тулы энергия |
| [6197 · 2](../batch-7/findings.tsv#L27) | sent_006509 | `щ` | `şç` | — | Ү^щ(Ө,ф) *дулкынча функцияләре белән тасвирланучы электронның тулы энергиясе |
| [6197 · 3](../batch-7/findings.tsv#L28) | sent_006509 | `Ө` | `Ö` | `θ` | Ү^щ(Ө,ф) *дулкынча функцияләре белән тасвирланучы электронның тулы энергиясе ( |
| [6197 · 4](../batch-7/findings.tsv#L29) | sent_006509 | `ф` | `f` | `φ` | Ү^щ(Ө,ф) *дулкынча функцияләре белән тасвирланучы электронның тулы энергиясе (H |
| [7469 · 29](../batch-8/findings.tsv#L64) | sent_007804 | `d` | `d` | — | адреслануы белән икенче төрле булган) башка бер аять белән (Әбү Бәкерне d Пәйгамбәребездән S соң иң яхшы кеше булуын раслый торган аять белән) – « |
| [7469 · 31](../batch-8/findings.tsv#L65) | sent_007804 | `S` | `S` | — | кенче төрле булган) башка бер аять белән (Әбү Бәкерне d Пәйгамбәребездән S соң иң яхшы кеше булуын раслый торган аять белән) – «Сезнең Аллаһ хозуры |
| [7535 · 56](../batch-8/findings.tsv#L67) | sent_007870 | `да` | `da` | — | генә тегенең артыннан атлыйм икән Эчтә шайтан утыра бит инде барыбызның да1 Үзең беләсең, җай гына чыксын I |
| [7535 · 62](../batch-8/findings.tsv#L68) | sent_007870 | `I` | `I` | — | Эчтә шайтан утыра бит инде барыбызның да1 Үзең беләсең, җай гына чыксын I |
| [7896 · 50](../batch-8/findings.tsv#L109) | sent_008235 | `б` | `b` | — | ының бик кыска әйтелешен һәм күтәрелеш буенча (по подъему) рус телендәге б авазыннан таррак булуын, һ.б. билгели. |
| [7896 · 55](../batch-8/findings.tsv#L110) | sent_008235 | `б` | `b` | — | күтәрелеш буенча (по подъему) рус телендәге б авазыннан таррак булуын, һ.б. билгели. |
| [7947 · 18](../batch-8/findings.tsv#L121) | sent_008287 | `IK` | `IK` | `1 K` | түбән температураларда гомуми җылысыешлыкка керткән өлешен арттыра, һәм IK чамасы температурада электрон газының җылысыешлыгы кристалл челтәре җылы |
| [8230 · 14](../batch-9/findings.tsv#L22) | sent_008577 | `МкВ` | `MkV` | `mkZv` | алент дозасы егәрлеге ачык җирдә рөхсәт ителгән дозаның егәрлегеннән 0,3 МкВ/сәг. артмаска тиеш, ә эксплуатацияләнә торган биналарның һавасында радон |
| [8434 · 1](../batch-9/findings.tsv#L51) | sent_008781 | `е` | `yı` | — | е коммунарларны кырып бетерергә билгеләнгәнен һәм шул ук вакытта шәһәрдән |

<a id="s03"></a>

## S03 · Mixed alphabets and lookalike characters

**[Applied in SQLite](S03-applied.json).** The [comparison file](S03-comparison.tsv) covers 12 corrected findings, the retained name Warialis, 21 supplemental corrections and six unchanged controls. Verified 33 source repairs in 22 sentences. Eleven affected both scripts, while the other 22 preserved the Latin output. The database backup and hashes are in the decision record. The training export remains unchanged.

| Case | Rows | Proposal | Reason |
|---|---|---|---|
| 1 | 5021 | callлап → сайлап, calllap → saylap | Select the experienced collective farm workers before training them. Compare сайлап алу at 2104 and 7557. The exact reading of the damaged prefix is inferred. PDF §§27, 33. |
| 2 | 9798 | Localирле → Җирле, Localirle → Cirle | Compare the opening in 9722 and [municipal usage](https://pravo.tatarstan.ru/tat/file/npa/2023-03/1173322/npa_ta_1173326.pdf#page=19). PDF §11 gives cir. |
| 3 | 5511 | үзӥөрешле → үзйөрешле, keep üzyöreşle | Same combine description as in 2353 and [Казан утлары](https://kazanutlary.ru/j-archive/journal-materials/1961-3/yoldyzym-1670233291). The й is already represented by y under §33. Preserve S01’s Юртыш. |
| 4 | 5704 | мытъ → мыть and supplemental готовитъ → готовить, keep mıtʼ and gotovitʼ | The [parallel exercise](https://edu.tatar.ru/storage/download/342561#page=200) confirms the infinitives. Keep the existing softness marks under [C08](clear.md#c08) and §35. |
| 5 | 6579, 7661, 9330 plus 2710 twice and 6392 | how, вам, ha → һәм, and how, vam, ha → häm | These join organizations and boards, specialists and chairs, sharpness and sensitivity, two pairs of export goods, and fields of work. Compare 5184, 9492 and 11029. The conjunction is inferred from syntax. See §§2, 17, 22. |
| 6 | 7375, supplemental | һә → һәм, hä → häm | This joins the computer and other office equipment. Several words in the same sentence lack a final letter. Retain the named letter һә / hä at 11668. |
| 7 | 5979 twice, 6182, 7153 twice plus 14 supplemental occurrences | Restore ѵ to ү in the 19 words with correct Latin readings. | Both occurrences of бѵлекчәсе refer to the same party branch. At 1785 preserve the hyphen and restore both components of үз-үзләрен. In әзерләү and Дәүләт the vowel combination gives w. See §§6, 31. Five uppercase Ѵ in Roman numerals retain V. |
| 8 | 1785, 1941, supplemental | оләшѵ → өләшү, oläşü → öläşü and жинѵче → җиңүче, jinüçe → ciñüçe | These two words have other damaged letters alongside ѵ. Compare [азык өләшү](https://tatar-inform.tatar/news/biektau-munitsipal-rayonynda-400-bash-syerga-is-pl-ng-n-ya-a-terlekchelek-kompleksy-achyldy-5538044) on a farm, өләшү in 5539 and җиңүче дип табылды in 6052. See §§4, 6, 11, 24. |
| 9 | 5976 | Retain Ваrialis / Warialis | No independently identified given name for this Заготзерно employee. The transcription preserves the visible form. The identity remains uncertain. |

**Original 13 findings**

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5021 · 25](../batch-6/findings.tsv#L5) | sent_005319 | `callлап` | `calllap` | `saylap` | ре үстерү звенолары тезу, моңа иң яхшы, эшлекле, тәҗрибәле колхозчыларны callлап алу һәм аларны укыту, өйрәтү мәсьәләләре белон турыдан-туры партия оешма |
| [5511 · 8](../batch-6/findings.tsv#L62) | sent_005816 | `үзӥөрешле` | `üzyöreşle` | — | Майдан МТСы комбайнчысы иптәш Гуме-ров узган ел үзӥөрешле комбайн беләп 942 гектар, Дөбьяз МТСы комбайнчысы питаш Абдуллин 634 гек |
| [5704 · 20](../batch-6/findings.tsv#L81) | sent_006010 | `мытъ` | `mıtʼ` | — | н күрсәтеп бару да (пешерергә — варить, готовитъ, печь; юарга — стирать, мытъ), рус телендә эквивалентлары булмаган сүзләрне (каз өмәсе, карга боткасы |
| [5976 · 37](../batch-6/findings.tsv#L116) | sent_006285 | `Ваrialis` | `Warialis` | — | ушып, партияга һәм хөкүмәткә рәхмәт белдерәбез,-диде «Заготзерно» ашчесе Ваrialis Гайнетдинов. |
| [5979 · 15](../batch-6/findings.tsv#L117) | sent_006288 | `кѵтәрѵ` | `kütärü` | — | ономия идарәсе председателе, «Педагогик хезмәткәрләрнен һонәри осталыгын кѵтәрѵ ѵзәге - «Педагог 13.ру»» учреждениесенен фәнни-методик эш буенча прорект |
| [5979 · 16](../batch-6/findings.tsv#L118) | sent_006288 | `ѵзәге` | `üzäge` | — | идарәсе председателе, «Педагогик хезмәткәрләрнен һонәри осталыгын кѵтәрѵ ѵзәге - «Педагог 13.ру»» учреждениесенен фәнни-методик эш буенча проректоры На |
| [6182 · 6](../batch-7/findings.tsv#L20) | sent_006494 | `бѵлекчәсе` | `bülekçäse` | — | «Бердәм Россия» партиясенен Торбеево жирле бѵлекчәсе Россия Федерациясе Президенты В.В. Путиннын Федераль Жыенга Юлламасында |
| [6579 · 8](../batch-7/findings.tsv#L63) | sent_006897 | `how` | `how` | `häm` | Чапаев исемендәге, «Коминтерн», Киров исемендәге колхоз партоешмаларының how идаряләренең, алардагы авыл хуҗалыгы белгечләренең сет өчен көрәш мәсьәл |
| [7153 · 20](../batch-8/findings.tsv#L19) | sent_007479 | `ѵткәргән` | `ütkärgän` | — | ары 8нче сыйныфта Равза Мокаддәс кызы Юмаева (икенче рәттә уннан икенче) ѵткәргән татар теле дәресендә торле милләт укучыларынын татар теле программасын ү |
| [7153 · 37](../batch-8/findings.tsv#L20) | sent_007479 | `кѵрделәр` | `kürdelär` | — | үләре, педагогик технологияләрне нәтижәле куллану күнекмәләрен булдыруны кѵрделәр. |
| [7661 · 11](../batch-8/findings.tsv#L81) | sent_007997 | `вам` | `vam` | `häm` | киның МТСы зонасы колхозлары терлекчеләренең, авыл хуҗалык белгечләренең вам колхоз председательләренең киңәшмәсе булып үтте, Анда килүчеләр, киңәшмә |
| [9330 · 38](../batch-10/findings.tsv#L46) | sent_009686 | `ha` | `ha` | `häm` | Сталинның бөгелмәс ихтыяры аның даһи күрсәтмәләре, чиктән тыш үткерлеге ha сизгерлеге, аталарча кайгыртучанлыгы гәүдәләнгән. |
| [9798 · 1](../batch-10/findings.tsv#L99) | sent_010160 | `Localирле` | `Localirle` | `Cirle` | Localирле үзидарә органнары һәм түрәләр үз компетенцияләре кысаларында гаризаларны |

<a id="s04"></a>

## S04 · Identities, initials and place names

**[Applied in SQLite and the occurrence approvals](S04-applied.json).** Cases 1–12 in the [comparison](S04-comparison.tsv) changed 12 original findings and four supplemental occurrences in 14 sentences. All 16 changed in Latin, including two approvals for Şmaryov. Fifteen also changed in Cyrillic across 13 sentences. The approved reading Гогин in 2685 remains tentative. Case 13 retains Сампгулапи / Sampgulapi in 9980 because the identity remains unconfirmed. Both findings in 7426 were already resolved in [J17](J17-applied.json). Verified all 297 affected pairs against the accumulated decisions. The training export remains unchanged.

The [source repair decision](../../../DATASET_CARD.md#script-confusion-and-source-repairs) governs the Cyrillic corrections. The sources identify the people and places. PDF §76 and the card govern capitalization and spelling.

| Case | Rows | Proposal | Evidence |
|---|---|---|---|
| 1 | 5209, 15075 | Шмелев → Шмарев, Şmelev → Şmaryov in 5209. Keep Шмарев and change Şmarev → Şmaryov in 15075. | Both are the economic council chair [А. Т. Шмарёв](https://tatarica.org/ru/razdely/istoriya/novejshee-vremya/personalii/shmaryov-aleksej-tihonovich). Use the spelling in 15075 and recover ё under [the card](../../../DATASET_CARD.md#L81) and §33. The linguist in 2294 remains Şmelyov. |
| 2 | 6885 | Әгъгләмовның → Әгъләмовның, Äğğlämovnıñ → Äğlämovnıñ | [Chelny’s list](https://shahrichalli.ru/news/kece-vatan/cally-ire-duslyk-gollamase) identifies Нәгыйм Хәйрислам улы Әгъләмов alongside Филимонов. One ğ under §16. |
| 3 | 7723 | Белорцерковская → Белоцерковская, Belortserkovskaya → Belotserkovskaya | Same commission as 2685 and the [archived account](https://base.permgaspi.ru/zvezda/print-content?id=19215). Preserve [ts for ц in names](../../../DATASET_CARD.md#L271). |
| 4 | 7818 | Ж. → Җ., J. → C. before Зәйнуллин | The [Academy publication](https://www.antat.ru/ru/iyli/publishing/book/2019/%D0%97%D0%B0%D0%BA%D0%B8%D1%80%D0%B7%D1%8F%D0%BD%D0%BE%D0%B2-2018-352%20%D1%81%D1%82%D1%80.pdf#page=5) prints Җ. in this list. See §11. |
| 5 | 7874 | ГАЛЬСКИЙ → ГАЛИЦКИЙ, GALʼSKİY → GALİTSKİY | The [parallel list](https://dspace.nplg.gov.ge/bitstream/1234/471569/1/Zaria_Vostoka_1943_N263.pdf#page=1) matches the sequence of all six names. Compare 14272. Leave ПАПИВин as printed. |
| 6 | 8138 | Булганнага → Булганинга, Bulğannağa → Bulganinğa | The same recipient’s full name follows in the dative. Keep g in the surname and ğ in the suffix under §§15–16. |
| 7 | 8367 | Стояров → Столяров, Stoyarov → Stolyarov | The same club appears earlier in the sentence. [Local reporting](https://kamskoe-ustie.ru/news/madaniat/madaniiat-anyn-tormys-escanlege) confirms its name. |
| 8 | 9163 | Мистер → Мисыр, Mister → Misır | Repeated territorial reference to Egypt in [the March report](https://dspace.nplg.gov.ge/bitstream/1234/482429/1/Zaria_Vostoka_1957_N56.pdf#page=4). Keep surrounding punctuation. |
| 9 | 9396, 1118 | В. П. Ленин → В. И. Ленин, V. P. Lenin → V. İ. Lenin. Also Лепин → Ленин, Lepin → Lenin in 1118. | The [stadium](https://www.luzhniki.ru/about/history/) and the party passage refer to [Владимир Ильич](https://bigenc.ru/t/statesmen). Preserve Üzak at 9396. |
| 10 | 9474 | Г. А. → А. И., G. A. → A. İ. | The [museum](https://cmvvs.ru/muzejnaya-deyatelnost/alleya-geroe-aviatorov/pokryshkin.html) identifies Александр Иванович Покрышкин. Apply both initials together. |
| 11 | 9742 | Ф. З. → Ф. Э., F. Z. → F. E. | [Феликс Эдмундович Дзержинский](https://docs.historyrussia.org/ru/nodes/481833-novosti-rassekretki). Compare 4998 and 20116. |
| 12 | 2685, tentative | Готин → Гогин, Gotin → Gogin | Row 7723 and the [Perm archive](https://base.permgaspi.ru/zvezda/print-content?id=19215) agree. [Another digitization](https://www.geneza.ua/sites/default/files/additional_info/10class/komisijaizzloczyniv.pdf#page=26) gives Гоцин. |
| 13 | 9980 | Retain Сампгулапи / Sampgulapi | The other committee members do not establish this person’s surname. No confirming original located. |

**Original 15 findings**

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5209 · 6](../batch-6/findings.tsv#L32) | sent_005511 | `Шмелев` | `Şmelev` | — | Татарстан совнархозы председателе А. Т. Шмелев республикада киләчәктә дә нефть промышленностеның, шулай ук нефть һәм га |
| [6885 · 35](../batch-7/findings.tsv#L99) | sent_007209 | `Әгъгләмовның` | `Äğğlämovnıñ` | `Äğlämovnıñ` | ишев, шулай ук, инде арабыздан киткән Социалистик Хезмәт Геройлары Н. Х. Әгъгләмовның, В. П. Филимоновның, В. И. Герасименконың, У. К. Наурбиевның тормыш иптә |
| [7426 · 27](../batch-8/findings.tsv#L57) | sent_007759 | `Жәләлетдинов` | `Jäläletdinov` | `Cäläletdinov` | еч, профессор Ж. Вәлиди һәм күренекле татар диалектологы профессор Л. Ж. Жәләлетдинов (Л. Жәләй) хезмәтләре аеруча зур роль уйнады. |
| [7426 · 29](../batch-8/findings.tsv#L58) | sent_007759 | `Жәләй` | `Jäläy` | `Cäläy` | Вәлиди һәм күренекле татар диалектологы профессор Л. Ж. Жәләлетдинов (Л. Жәләй) хезмәтләре аеруча зур роль уйнады. |
| [7723 · 24](../batch-8/findings.tsv#L92) | sent_008061 | `Белорцерковская` | `Belortserkovskaya` | `Belotserkovskaya` | шәһәрендәге Николаев чиркәве настоятеле Иоанн Протопопов, йорт хозяйкасы Белорцерковская, врачлар П. Гогин, В. Кощеев, Р. Гарницын. |
| [7818 · 22](../batch-8/findings.tsv#L102) | sent_008157 | `Ж` | `J` | `C` | . Ганиева, И. Нигъмәтуллина, Х. Миңнегулов, Э. Нигъмәтуллин, Н. Хисамов, Ж. Зәйнуллин, О. Кадыйров, Ә. Сибгатуллина, Д. Заһидуллина, А. Саяпова, Ф. |
| [7874 · 3](../batch-8/findings.tsv#L106) | sent_008213 | `ГАЛЬСКИЙ` | `GALʼSKİY` | `GALİTSKİY` | Сугышларда генерал-лейтенант ГАЛЬСКИЙ, генерал-лейтенант ШВЕЦОВ гаскәрләре, генерал-лейтенант ОСЛИКОВСКИЙ кава |
| [8138 · 8](../batch-9/findings.tsv#L11) | sent_008482 | `Булганнага` | `Bulğannağa` | `Bulganinğa` | СССР Министрлар Советы Председателе илгэш Н. А. Булганнага 60 яшь тулу уңае белән һәм аның Коммунистлар партиясенә һәм совет халкын |
| [8367 · 31](../batch-9/findings.tsv#L42) | sent_008714 | `Стояров` | `Stoyarov` | `Stolyarov` | ов исемендәге клубка бирү план үтәлешенә тискәре йогынты ясый, шунлыктан Стояров исемендәге клубны фильмнар белән тәэмин итү 1 октябрьдан... договор төзе |
| [9163 · 15](../batch-10/findings.tsv#L29) | sent_009516 | `Мистер` | `Mister` | `Misır` | утырышында аскан чыгышында совет вәкиле А. А. Соболев Израил гаскәренең Мистер территориясеннән. һичбер шартсыз чыгарга тиешлекләрен һәм шуннан соң Мис |
| [9396 · 25](../batch-10/findings.tsv#L53) | sent_009752 | `П` | `P` | `İ` | рассасының буеннан-буена Бөтенсоюз авыл хуҗалыгы күргәзмәсеннән, алып В. П. Ленин исемендәге Үзак стадионга кадәр тезелделәр. |
| [9474 · 11](../batch-10/findings.tsv#L62) | sent_009831 | `Г` | `G` | `A` | Бөтен дөньяга мәгълүм булган өч тапкыр Советлар Союзы Геройлары очучы Г. А. Покрышкинның һәм И. Кожедубның гаскәри кыюлыкларында, „Алтын йолдыз“ |
| [9474 · 12](../batch-10/findings.tsv#L63) | sent_009831 | `А` | `A` | `İ` | Бөтен дөньяга мәгълүм булган өч тапкыр Советлар Союзы Геройлары очучы Г. А. Покрышкинның һәм И. Кожедубның гаскәри кыюлыкларында, „Алтын йолдыз“ ка |
| [9742 · 16](../batch-10/findings.tsv#L87) | sent_010103 | `З` | `Z` | `E` | ыннан берсе, кристаль чиста кеше, ВЧК ның беренче председателе булган Ф. З. Дзержинскийның көндәлек дәфтәреннән алынган өземтә безнең партиябезнең |
| [9980 · 4](../batch-10/findings.tsv#L122) | sent_010342 | `Сампгулапи` | `Sampgulapi` | — | Бюро членнары Зиннатуллин, Сампгулапи, Рахимов, Саттаров иптәшләр партия карарларын уточен масса-кулем чаралар |

<a id="s05"></a>

## S05 · Missing spaces in administrative and descriptive phrases

**[Applied in SQLite](S05-applied.json).** The [comparison file](S05-comparison.tsv) lists 16 original findings and six supplemental occurrences in 15 sentences. The additional six are both joins in 12473 and 16911, plus one each in 14449 and 28266. All 22 approved spaces were inserted in both scripts. The 22 affected annotations became 44 tokens. All 312 affected pairs matched the accumulated decisions after reopening SQLite. Export and manifest unchanged.

The card generally preserves [printed boundaries](../../../DATASET_CARD.md#L72), including [unusual joins](../../../DATASET_CARD.md#L93). These targets reproduce the source spacing faithfully. The approved exception for these 22 accidental joins preserves letters, capitalization, punctuation, existing spaces and the internal hyphen in килеш-килбәтенә. The in-memory preview reversed exactly and produced unique sources, targets and pairs across all 29,550 rows.

PDF §42 supports separate words in коммуникация чаралары, §44 preserves the paired expression in [бөтен килеш-килбәтенә](https://gaffar.ru/creative/95), and §49 separates башлап җибәрүләрен. The [parallel address](https://pravo.tatarstan.ru/file/npa/2024-11/1499377/npa_1499378.pdf#page=2) distinguishes пгт from Васильево. [Official usage](https://pravo.tatarstan.ru/tat/index.htm?limit=10&limit=50&npa_id=1827754&page=202) distinguishes Урман Асты Шонталасы from авыл җирлеге. The second mention in 28266 already separates Чуаш Чүпрәле авыл җирлеге.

**Original 16 findings**

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [9015 · 8](../batch-10/findings.tsv#L6) | sent_009365 | `артыккүләмле` | `artıqkülämle` | `artıq külämle` | «Сәләт» берләшмәсендә татар телен белүгә юнәлдерелгән 50-дән артыккүләмле проектлар тормышка ашырыла: интеллектуаль сәләтле балалар һәм яшьләр иҗа |
| [9030 · 20](../batch-10/findings.tsv#L7) | sent_009380 | `үткәрүюлы` | `ütkärüyulı` | `ütkärü yulı` | ында сөйләде һәм хәрбиләргә кирәкле әйберләр җыюны оештырган, референдум үткәрүюлы белән Русия Федерациясе составына кергән Донецк һәм Луганск Халык Респуб |
| [9097 · 31](../batch-10/findings.tsv#L15) | sent_009448 | `бөтенкилеш-килбәтенә` | `bötenkileş-kilbätenä` | `böten kileş-kilbätenä` | лган, балаларча беркатлы, саф күңелле, эш белән илһамланып яшәве йөзенә, бөтенкилеш-килбәтенә чыгып торган кеше — шулай тиз арада гына донъя куяр да, миңа аның хатлар |
| [9138 · 9](../batch-10/findings.tsv#L21) | sent_009491 | `үсентеләргәзыян` | `üsentelärgäzıyan` | `üsentelärgä zıyan` | Агач кисү урыны белән чиктәш территориядә газонга, яшел үсентеләргәзыян килгән очракта, эшләр башкаручытерритория хуҗасы һәм контроль органнары |
| [9138 · 13](../batch-10/findings.tsv#L22) | sent_009491 | `башкаручытерритория` | `başqaruçıterritoriä` | `başqaruçı territoriä` | чиктәш территориядә газонга, яшел үсентеләргәзыян килгән очракта, эшләр башкаручытерритория хуҗасы һәм контроль органнары белән аларның үз компетенциясе чикләрендә |
| [9166 · 21](../batch-10/findings.tsv#L30) | sent_009519 | `укытуныңтөп` | `uqıtunıñtöp` | `uqıtunıñ töp` | ча методик тәкъдимнәр бирелә, «Туган тел һәм туган тел әдәбияты» өлкәсен укытуныңтөп дидактик юнәлешләре һәм принциплары күрсәтелә, сөйләм компетенциясен үст |
| [9373 · 20](../batch-10/findings.tsv#L51) | sent_009729 | `башлапҗибәрүләрен` | `başlapcibärülären` | `başlap cibärülären` | сменалар, бригадалар арасында социалистик ярышны, стахановчыларның гүзәл башлапҗибәрүләрен дәвам иттерү, аны бөтен фабрикага күчерү өчен фабком һәм фабрика партия |
| [9537 · 6](../batch-10/findings.tsv#L69) | sent_009896 | `коммуникациячаралары` | `kommunikatsiäçaraları` | `kommunikatsiä çaraları` | «Белем һәм тәрбия бирүдә гаммәви коммуникациячаралары һәм яңа технологияләрнең роле», «Татар журналистикасында мәгариф басмала |
| [9694 · 7](../batch-10/findings.tsv#L80) | sent_010055 | `Чүпрәлеавыл` | `Çüpräleawıl` | `Çüpräle awıl` | Татарстан Республикасы Чүпрәле муниципаль районы Чуаш Чүпрәлеавыл җирлеге Башкарма комитетының 2023 елның 1 февраленнән «Татарстан Республ |
| [9694 · 19](../batch-10/findings.tsv#L81) | sent_010055 | `Чүпрәлеавыл` | `Çüpräleawıl` | `Çüpräle awıl` | 1 февраленнән «Татарстан Республикасы Чүпрәле муниципаль районының Чуаш Чүпрәлеавыл җирлегендә җирләү хезмәтләренең гарантияләнгән исемлеге нигезендә күрсәт |
| [9751 · 30](../batch-10/findings.tsv#L89) | sent_010113 | `пгтВасильево` | `pgtVasilʼyevo` | `pgt Vasilʼyevo` | «Интернет» челтәрендә, шулай ук мәгълүмати стендларында буенча адреслар: пгтВасильево урамы, Ирек, д. 1 (бина Башкарма комитеты), ур Бәйрәм ур., 9(поселковая |
| [9752 · 8](../batch-10/findings.tsv#L90) | sent_010114 | `Шонталасыавыл` | `Şontalasıawıl` | `Şontalası awıl` | Татарстан Республикасы Алексеевск муниципаль районының Урман Асты Шонталасыавыл җирлегендә муниципаль хезмәт турында әлеге Нигезләмә (алга таба – Нигезл |
| [9752 · 22](../batch-10/findings.tsv#L91) | sent_010114 | `районыныңУрман` | `rayonınıñUrman` | `rayonınıñ Urman` | әмә (алга таба – Нигезләмә) Татарстан Республикасы Алексеевск муниципаль районыныңУрман Асты Шонталасыавыл җирлегендә муниципаль хезмәт оештыру өлкәсендәге мөнә |
| [9752 · 24](../batch-10/findings.tsv#L92) | sent_010114 | `Шонталасыавыл` | `Şontalasıawıl` | `Şontalası awıl` | езләмә) Татарстан Республикасы Алексеевск муниципаль районыныңУрман Асты Шонталасыавыл җирлегендә муниципаль хезмәт оештыру өлкәсендәге мөнәсәбәтләрне җайга са |
| [9752 · 37](../batch-10/findings.tsv#L93) | sent_010114 | `Шонталасыавыл` | `Şontalasıawıl` | `Şontalası awıl` | мәт оештыру өлкәсендәге мөнәсәбәтләрне җайга сала (алга таба –Урман Асты Шонталасыавыл җирлеге). |
| [9955 · 15](../batch-10/findings.tsv#L119) | sent_010317 | `муниципальрайоны` | `munitsipalʼrayonı` | `munitsipalʼ rayonı` | Интернетның мәгълүмати-телекоммуникация челтәрендәге веб-адресы һәм Лаеш муниципальрайоны рәсми сайтының Интернетның мәгълүмати-телекоммуникация челтәрендәге веб- |

<a id="s06"></a>

## S06 · Hyphens, broken words and other lost boundaries

**[Applied in SQLite and export code](S06-applied.json).** The [comparison](S06-comparison.tsv) covers 16 original findings in 14 sentences. The 27 approved paired edits in 13 sentences include 13 supplemental spans and the tentative readings in cases 12 and 13. Case 14 resolves two findings with one exact source exclusion. All 325 edited pairs and four comparison records passed verification after reopening SQLite. Export and manifest unchanged.

| Case | Row | Proposal and evidence |
|---|---|---|
| 1 | 6047 | Restore өчен счет / öçen sçot. Compare 14884 and 26493. Apply the [card’s ё reading after ч](../../../DATASET_CARD.md#L136). |
| 2 | 8624 | Restore бурычлылар / burıçlılar. The copy in 15612 has the same source ID and confirms the plural predicate. |
| 3 | 9006 | үсеш-үзгәрешендә / üseş-üzgäreşendä. Compare 8880 and PDF §44. |
| 4 | 9721 | үз-үзеннән / üz-üzennän. Compare 9157 and PDF §54. |
| 5 | 9757 | гореф-гадәтләренә / ğoref-ğadätlärenä. Compare 3121 and PDF §44. Leave the unrelated triple л as printed. |
| 6 | 9803 | саклаучыларның икенчесе-әти / saqlawçılarnıñ ikençese-äti and кайгыртырга туры / qayğırtırğa turı. Preserve the printed dash and other punctuation. |
| 7 | 9862 | санавын / sanawın. Compare 15457, 23701 and 25511. PDF §31 supports w. |
| 8 | 9947 | Д-ов, Ме-рт / D-ov, Me-rt. The [volume preface](https://lkprf.ru/library/4487.html) identifies the abbreviated addressees. Retain the Tatar construction. |
| 9 | 9889 | The indexed excerpt of the [Tatar astronomy textbook](https://ru.djvu.online/file/ABEv5IgxfkOtd) supports өермәләре тудыра / öyermäläre tudıra and only one copy of магнит кырына тәэсир итеп, анда / magnit qırına täʼsir itep, anda. Remove words 13–17 and their trailing space on both sides. |
| 10 | 7989 | The [1958 report](https://elib.uraic.ru/bitstream/123456789/11639/1/0011686.pdf#page=2) identifies the exhibition, river and farm. Reconstruct Бөтенсоюз, күргәзмәсендә, елгасы, Сталин, җитештерү, өлкәсендә, исәпләнә. Keep Һәр. Compare 20305. |
| 11 | 8014 | Restore төрек дөньясының игътибарына, таныту мөмкинлеген, Илдус and Тархановка from 19451, which has the same source ID. The [cabinet roster](https://okn.tatarstan.ru/file/pub/pub_1768122.pdf#page=9) confirms the minister’s surname and initials. Preserve Газиз халкының. For sent_008357 replace approval 35 Таһировка with 34 Тархановка and move Сәхаповка from 43 to 42, as in sent_019880. Indices are zero-based. |
| 12 | 8092 | Tentatively restore өлкәдә казанышлары / ölkädä qazanışları. No exact parallel found. Leave Боек for S07. |
| 13 | 9980 | Tentatively read уточен as үтәү өчен / ütäw öçen after карарларын. Compare 9649, 10170 and 12066. Also restore масса-күләм / massa-küläm and җәелдерү / cäyelderü. Keep Sampgulapi. |
| 14 | 7882 | Exclude only the exact sent_008221 text from training, retaining the original SQLite record as in [the earlier layout decision](../review-1-5/source-review.md#s04). Even with the likely local reading вакыт кадерен / waqıt qaderen, the training passage stops at осталык and an unrelated grain haulage report begins. No reliable continuation was found. |

**Verified export impact.** The repairs made the pairs at 6047 and 8624 identical to those at 26493 and 15612 respectively. The exporter kept the first eligible IDs and omitted sent_026937 and sent_016019. S06 also excluded sent_008221. All records remain in SQLite. See S08 for the final count. Row numbers in the table and TSV refer to the frozen baseline.

**Original 16 findings**

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [6047 · 24](../batch-7/findings.tsv#L6) | sent_006358 | `өченсчеи` | `öçensçei` | `öçensçot` | сация бәясен түләү кирәклеге турында хәбәрнама, компенсация бәясен түләү өченсчеи; агачларны, куакларны кисүгә, ябалдашларын кыскартуга, утыртуга һәм күче |
| [7882 · 22](../batch-8/findings.tsv#L107) | sent_008221 | `вакытнадерен` | `waqıtnaderen` | `waqıt qaderen` | ехнология нигезендә берничә сәгать белән генә исәпләнә торган эш һәм аны вакытнадерен белүчеләр таң яктысында башлап, башактан иртәнге чык кипкәндә төгәллиләр |
| [7882 · 36](../batch-8/findings.tsv#L108) | sent_008221 | `осталык` | `ostalıq` | — | актан иртәнге чык кипкәндә төгәллиләр: яшьләргә махсус курслар оештырып, осталык «Татарский» ат заводы ындырыннан Куйбышев кабул итү пунктына ике көнгә 9 |
| [7989 · 4](../batch-8/findings.tsv#L123) | sent_008331 | `күргәзмәсеиде` | `kürgäzmäseide` | `kürgäzmäsendä` | Бетепсоюз авыл хуҗалыгы күргәзмәсеиде катнашучы, Москва өлкәсе Луховицк районының Ока олгасы үзәнлегендә урнаш |
| [8014 · 20](../batch-9/findings.tsv#L2) | sent_008357 | `тотрыклы-рына` | `totrıqlı-rına` | — | ык хәрәкәте юлбашчысы Гаяз Исхакыйның бай әдәби мирасын тирән деньясының тотрыклы-рына тәкъдим ителү һәм аның исеменә китерелгән биргән Татарстан Республикасы |
| [8092 · 26](../batch-9/findings.tsv#L9) | sent_008436 | `олкодоказанышлары` | `olkodoqazanışları` | `ölkädä qazanışları` | ың узган гасырлардагы һәм хәзерге замандагы әдәби, архитектура һәм башка олкодоказанышлары турында; безнең районны танытуга үз өлешләрен керткән кешеләр турында; Б |
| [8624 · 36](../batch-9/findings.tsv#L70) | sent_008972 | `бурычлыКозлар` | `burıçlıQozlar` | — | уңышлы кышлатуға, язгы чочуне үрнәк хәзерлек белән үткәрүгә юнәлдерергэ бурычлыКозлар. |
| [9006 · 39](../batch-10/findings.tsv#L4) | sent_009356 | `үсешүзгәрешендә` | `üseşüzgäreşendä` | `üseş-üzgäreşendä` | , гомумән, берничә хатын-кыз мисалында гына да җәмгыять тормышында, аның үсешүзгәрешендә татар хатын-кызының әһәмиятле роль уйнавы күрсәтелгән. |
| [9721 · 28](../batch-10/findings.tsv#L86) | sent_010082 | `үзүзеннән` | `üzüzennän` | `üz-üzennän` | , шуңа ирешеп, гаилә корып, авыл халкына хезмәт итеп яшәүче дин әһеленең үзүзеннән, тормыш рәвешеннән канәгать булмавы, югарырак омтылып та идеалларының че |
| [9757 · 43](../batch-10/findings.tsv#L94) | sent_010119 | `горефгадәтләренә` | `ğorefğadätlärenä` | `ğoref-ğadätlärenä` | рничә телдә сөйләм күнекмәләрен үстерүгә китерә; төрле халыкларның милли горефгадәтләренә якынайта. |
| [9803 · 4](../batch-10/findings.tsv#L100) | sent_010165 | `саклаучыларныңикенчесе-әти` | `saqlawçılarnıñikençese-äti` | `saqlawçılarnıñ ikençese-äti` | Гаилә учагын сүндермичә саклаучыларныңикенчесе-әти.”Ата-тормыш тоткасы”мәкале гаиләдә ата кешенең дәрәҗәсе гаять зур икәнле |
| [9803 · 43](../batch-10/findings.tsv#L101) | sent_010165 | `кайгыртыргатуры` | `qayğırtırğaturı` | `qayğırtırğa turı` | бары тик әти үзе генә тәрбияли ала.Әти кешегә күбрәк гаиләнең матди ягын кайгыртыргатуры килә,ләкин бала тәрбияләүдә дә ул әни белән беррәтән торырга тиеш. |
| [9862 · 41](../batch-10/findings.tsv#L108) | sent_010224 | `сана-ын` | `sana-ın` | `sanawın` | олга кул кую алдыннан КВЖД өчен соңгы взнос һичшиксез түләнергә тиеш дип сана-ын белдереп җавап бирде. |
| [9889 · 19](../batch-10/findings.tsv#L112) | sent_010251 | `өермәләреттудыра` | `öyermälärettudıra` | `öyermäläre tudıra` | ң магнит кырына тәэсир итеп, анда магнит кырына тәэсир итеп, анда магнит өермәләреттудыра, ә болары, үз нәүбәтендә, корылмалы кисәкчекләрнең атмосфераның түбәнрәк |
| [9947 · 28](../batch-10/findings.tsv#L117) | sent_010309 | `Ме` | `Me` | — | лән беседа, «Комсомольская Правда» редакциясе членнарына хат һәм Д - ов, Ме рт һәм Ермаковский иптәшләргә хатлар беренче тапкыр басылалар. |
| [9980 · 10](../batch-10/findings.tsv#L123) | sent_010342 | `уточен` | `utoçen` | — | ры Зиннатуллин, Сампгулапи, Рахимов, Саттаров иптәшләр партия карарларын уточен масса-кулем чараларының бөтен бер комплексын үткәрергә, шул исәптән лекц |

<a id="s07"></a>

## S07 · Possible misreadings in ordinary words and repeated expressions

**[Applied in SQLite](S07-applied.json).** The [comparison file](S07-comparison.tsv) lists all 39 paired repairs in 21 sentences, including 14 original findings and 25 supplemental edits. The approved tentative readings in 6742, 7224 and 7430 remain documented below. Added the contextual review in 6742 and updated the one in 7224. After reopening SQLite, all 342 changed pairs and four controls matched. The exclusion and duplicates from S06 are unchanged. The export was deferred at this step. A supplemental citation correction has no original word number because the misread digit was outside the word tokens. Offsets and word numbers use the frozen export. Separate live columns account for prior changes, including the S06 word split in 8092. Verification used the baseline offsets.

| Case | Rows | Proposal and evidence |
|---|---|---|
| 1 | 5970 | культязма → кулъязма / qulyazma. [Kazan Utlary](https://kazanutlary.ru/images/uploads/ckeditor/pdf/5f1db169dd21e_1993_11.pdf#page=179) identifies the handwritten journal Парлак. Compare 5980. PDF §§20 and 33. |
| 2 | 7537 | бвиш → баш / baş. The [pension history](https://djvu.online/file/OPYpjnfyuUkS2) confirms the chief (senior) accountant title in this list. |
| 3 | 7705 | принөип → принцип / prinsip. Three intact examples in this sentence. The [card](../../../DATASET_CARD.md#L60) gives s after a consonant. |
| 4 | 7944 twice | партизаниар → партизаннар / partizannar. The two intervening plurals are intact. |
| 5 | 8092, 9686 twice, 26027 | Боек → Бөек / Böyek in the war and country names. Use lowercase бөек / böyek in praise of the Soviet people. Compare 37, 701, 1794 and 24233. Leave боекканын in 2456 alone. |
| 6 | 440 ×4, 759, 5511 ×2, 7872, 8138 ×2, 12016 | питаш, иптөш, иптеш and илгэш → иптәш / iptäş. All 11 introduce people by title in lists or the two references to Булганин. Preserve the names and initials. |
| 7 | 6974 | Restore трансформацияли / transformatsiäli and [8, б.199] / [8, b.199]. The [KFU proceedings](https://kpfu.ru/portal/docs/F_1409755032/Materialy.VIII.Mezhdunarodnoj.tjurkologicheskoj.konferencii.Islam.i.tjurskij.mir.pdf#page=121) show the missing н and page abbreviation. Preserve язуы and the surrounding text. |
| 8 | 6644, 2378, 17571 | Restore й in the second component of икейөз-өчйөзпроцентчылар / ikeyöz-öçyözprotsentçılar and in both standalone forms өчйөз / öçyöz. Compare 2492 and the paired икейөз in 17571. PDF §47 separates ordinary numerals. Preserve the historical printed joins in these output-based titles under the [card](../../../DATASET_CARD.md#L72). |
| 9 | 6742 | Tentative Конец → Конең / Koneñ. The [parallel Russian passage](https://dostoevskiyfyodor.ru/lenin/wp-content/uploads/sites/226/2017/02/lenin-v.-polnoe-sobranie-sochinenij.-tom-30-filosoff.org_.pdf#page=132) identifies “and company”. Compare Ко in 24088 from the same source and front suffixes in 370 and 5035. The genitive ending and exact abbreviation remain inferred. Leave конец / konets in 4906. |
| 10 | 7224 | Tentative тоташП → тоташып / totaşıp before торучы. The surviving П favors the converb over тоташ. PDF §49 addresses separation from the auxiliary. The exact text could not be located. |
| 11 | 7430, 5199 | Contextual reconstruction below. The exact original was not located. Preserve the approved таэмин / taʼmin. In 5199 the same infinitive occurs in беян итерга, proposed as бәян итәргә / bäyän itärgä. |

**Case 11, approved reconstruction of row 7430.** The wording around analysis and next-day planning is the least certain part. Rows 8032 and 29324 support анализ ясап. Rows 1408 and 17608 have яңа чараларны.

> Көнлек эш нәтиҗәләрен колхоз һәм партия активының киң катнашында тикшерүне, аңа анализ ясап, киләсе көнгә яңа чаралар билгеләүне, Бөек Октябрь социалистик революциясенең 40 еллыгы хөрмәтенә алынган йөкләмәләрне уңышлы үтәү өчен киң көрәш оештыруны таэмин итәргә.

> Könlek eş näticälären kolxoz häm partiä aktivınıñ kiñ qatnaşında tikşerüne, aña analiz yasap, kiläse köngä yaña çaralar bilgeläwne, Böyek Oktyabrʼ sotsialistik revolyutsiäseneñ 40 yıllığı xörmätenä alınğan yöklämälärne uñışlı ütäw öçen kiñ köräş oyıştırunı taʼmin itärgä.

**Original 14 findings**

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [5970 · 7](../batch-6/findings.tsv#L115) | sent_006279 | `культязма` | `kulʼtyazma` | `qulyazma` | Бабич бу елларда мәдрәсәдәге «Парлак» исемле культязма әдәби журналның мөхәррире вазифасын башкара (үзе киткәч, шагыйрь журналн |
| [6644 · 18](../batch-7/findings.tsv#L69) | sent_006962 | `икейөз-өчиөзпроцентчылар` | `ikeyöz-öçiözprotsentçılar` | `ikeyöz-öçyözprotsentçılar` | гышчан дуслыкның ныгуына җавап итеп, киләчәктә тагын да яхшырак эшләргә, икейөз-өчиөзпроцентчылар санын күп тапкырлар арттырырга, моның өчен хезмәт дисциплинасын югары дә |
| [6742 · 9](../batch-7/findings.tsv#L84) | sent_007063 | `Конец` | `Konets` | `Koneñ` | Бу мәкаләдә, үзеннән-үзе билгеле, Зюдекумның, Легинның, Шейдеманның һәм Конец, Германия социал-демократик партиясенең барлык күпчелегенең, шулай ук Ге |
| [6974 · 44](../batch-7/findings.tsv#L110) | sent_007299 | `трасформацияли` | `trasformatsiäli` | — | , аның барлык мөһим үзенчәлекләрен бергә төйни һәм яңа шартлар нигезендә трасформацияли» дип язуы белән, әлбәттә, хаклы иде [8, 6.199]. |
| [7224 · 13](../batch-8/findings.tsv#L34) | sent_007551 | `тоташП` | `totaşP` | `totaşıp` | ртелә торган ятмаларында түбән ятучы горизонтларын, яисә әлеге ятмаларга тоташП торучы территорияләрне геологик өйрәнү максатларында җирле әһәмияттәге җ |
| [7430 · 13](../batch-8/findings.tsv#L59) | sent_007763 | `леан` | `lean` | — | җәләрен колхоз һәм партия активының киң катнашында тикшерүне, ада анализ леан, каләсе конго ица чаралар билгеләүне, Бөек Октябрь социалистик революция |
| [7537 · 24](../batch-8/findings.tsv#L69) | sent_007872 | `бвиш` | `bviş` | `baş` | колхоз производствосының төрле звеноларында эшләүче колхоз белгечләрен, бвиш (өлкән) бухгалтерларны, колхоз механизаторларын һәм шулай ук тәрбиячесен |
| [7705 · 36](../batch-8/findings.tsv#L86) | sent_008042 | `принөип` | `prinöip` | `prinsip` | зма сөйләмен башкорт теленең язма сөйләме белән чагыштырып өйрәнү дә бер принөип булып тора. |
| [7872 · 18](../batch-8/findings.tsv#L105) | sent_008211 | `питаш` | `pitaş` | `iptäş` | теле Хөнипов, КПССның Чистай райкомы секретаре иптәш Полющенков, инженер питаш Хализов, Татарстан АССР Министрлар Советы председателе урынбасары күргәз |
| [7944 · 9](../batch-8/findings.tsv#L119) | sent_008284 | `партизаниар` | `partizaniar` | `partizannar` | «Ватан сугышы партизанына» дигән беренче дәрәҗәле медаль белән партизаниар, партизан отрядларының начальниклар составы һәм партизаннар хәрәкәтен ое |
| [7944 · 33](../batch-8/findings.tsv#L120) | sent_008284 | `партизаниар` | `partizaniar` | `partizannar` | әткән өчен, безнең ватаныбыз өчен немец-фашист басып алучыларның тылында партизаниар хәрәкәтендә батырлык, геройлыклары һәм күренекле уңышлары өчен бүләкләнә |
| [8092 · 36](../batch-9/findings.tsv#L10) | sent_008436 | `Боек` | `Boyıq` | `Böyek` | ы турында; безнең районны танытуга үз өлешләрен керткән кешеләр турында; Боек Ватан сугышы геройлары, ветераннары һәм хәзерге заман геройлары турында |
| [9686 · 3](../batch-10/findings.tsv#L76) | sent_010047 | `Боек` | `Boyıq` | `Böyek` | СССР белән Боек Британия арасындагы килешүгә ике ел тулу уңае белән, Боек Британиядән чи |
| [9686 · 12](../batch-10/findings.tsv#L77) | sent_010047 | `Боек` | `Boyıq` | `Böyek` | СССР белән Боек Британия арасындагы килешүгә ике ел тулу уңае белән, Боек Британиядән чит ил эшләре министры Иден, парламентның общиналар палатасы |

<a id="s08"></a>

## S08 · Other source readings and missing letters

**[Applied in SQLite](S08-applied.json).** The [comparison file](S08-comparison.tsv) covers eight original findings and 19 related edits in 14 sentences. The 27 approved repairs include 22 high-confidence readings, one inferred title and four tentative reconstructions. Columns for row, word and offsets use the frozen export. The live offsets account for the S06 changes in 9980. The ledger finding at word 15 in 9171 covers the second half of a proposed join at words 14–15. The span in 9758 includes the preceding bullet.

| Case | Row | Proposal and evidence |
|---|---|---|
| 1 | 8576 | Restore белгәннән соң / belgännän soñ and сатып алынган / satıp alınğan. Compare 3715 and 2009. The two щ occupy the positions of ә under PDF §2. |
| 2 | 8651 | Restore очрый торган / oçrıy torğan. Compare 196 and 516. The genuine noun орган / organ in 682 has a different function. Update the occurrence review. PDF §§16, 29, 49. |
| 3 | 9843 | иикадәр → никадәр / niqadär in a construction with two instances of шул кадәр. Compare 28940. Preserve the printed такдим under the [card](../../../DATASET_CARD.md#L93). |
| 4 | 9868 | халыкнҢ → халыкның / xalıqnıñ. Restore the genitive and update the occurrence review. Compare 557. PDF §§7, 24. The exact wording behind бозып гражданнар is uncertain. Leave it unchanged. |
| 5 | 9888, 3034 | үз-үзенңе → үз-үзеңне / üz-üzeñne. Both stage directions use the same reflexive. Preserve the first үз and the hyphen. The second component has the possessive -ең followed by -не. PDF §§23, 24, 54. |
| 6 | 9758, 7345 | Restore таң ату / tañ atu. The [published essay](https://assets.ctfassets.net/39onfl0s0lfd/7jYGXa4kSE6JAui7dI6oGM/be7373f5f2399c574d7da34fa422bc22/4.pdf#page=3) and 7345 support removing the bullet in 9758. Preserve the later hyphen. Rows 900 and 3770 retain гаң-гаң / ğañ-ğañ for the sound of geese. |
| 7 | 8288 | Restore яшьләрнең, тыңладык, предприятиеләренең, хезмәтен, сәүдә, күтәрү and мөрәҗәгать. The lost prefix пред- is tentative. Compare 6965. No reconstruction of missing clauses is proposed. |
| 7 | 189, 9980, 13197, 13997 | Also restore күтәрү / kütärü for raising productivity, an educational or technical level, or crop yields. In 189 restore потеш → иптәш / iptäş before Н. С. Хрущев by analogy with S07 case 6. The title is inferred. |
| 8 | 9171 | Join берләштерү го → берләштерүгә / berläşterügä and restore юнәлдерелгән тырышлыкларын / yünälderelgän tırışlıqların. Compare 21459. Unlike го мер in 2700, the detached letters here form a dative suffix. |
| 8 | 9171 | The [January 1957 declaration](https://dspace.nplg.gov.ge/bitstream/1234/482139/1/Zaria_Vostoka_1957_N17.pdf#page=1) establishes the German, Korean and Vietnamese referents and the subsequent collective security discussion. Tentatively restore пелен → немец / nemes and Урок декларационна → Уртак декларациядә / Urtaq deklaratsiädä. The Russian source does not establish exact Tatar wording. Apply the [card’s ц rule](../../../DATASET_CARD.md#L60). Retain surrounding punctuation and capitalization. |

**[Verified export impact](J01-S08-release.json).** Updated contextual reviews in 8288, 8651 and 9868. After both repairs 9758 (sent_010120) duplicates 7345 (sent_007675). Both records remain in SQLite and only the earlier ID remains in training. Together with S06, the export now has 29,546 pairs and sent_010362 is at row 9,998.

**Original eight findings**

| Row · word | Sentence ID | Cyrillic | Current | Proposed | Source context |
|---|---|---|---|---|---|
| [8288 · 7](../batch-9/findings.tsv#L32) | sent_008635 | `лшьләрнең` | `lşlärneñ` | `yäşlärneñ` | Без анда «Совет сәүдәсе культурасын күтәрүдә лшьләрнең роле» дигән темага доклад тыңладых, приятиеләренең барлык яшь работникла |
| [8576 · 35](../batch-9/findings.tsv#L63) | sent_008923 | `белгщннщн` | `belgşçnnşçn` | `belgännän` | тнең хакы үзгәргәндә, сатып алучы байлыкның нигезсез алынганлыгы турында белгщннщн соң аның хакын шул вакытта ук түләмәгән булса, шуңа бәйле зыяннарны да т |
| [8651 · 9](../batch-9/findings.tsv#L74) | sent_008999 | `орган` | `orğan` | `torğan` | радио-телевидениедә яңгыраган сөйләмнәрне, гәҗит сәхифәләрендә еш очрый орган корама җөмләләрне, балалар язган хатлардагы шул төчелекне очраткач, уйла |
| [9171 · 15](../batch-10/findings.tsv#L31) | sent_009524 | `го` | `go` | `gä` | хөкүмәтләре пелен, Корея һәм Вьетнам халыкларының үз илләрен берләштерү го юнәлдерелгэн тырышлыкларып яклауларын белдерделәр, Урок декларационна та |
| [9758 · 8](../batch-10/findings.tsv#L95) | sent_010120 | `гаң` | `ğañ` | `tañ` | Габдулла Тукай «Җәйге таң хатирәсе» дигән шигырендә •гаң ату күренешен шундый нәфис буяулар белән, шулкадәр соклангыч итеп сурәтл |
| [9843 · 4](../batch-10/findings.tsv#L106) | sent_010205 | `иикадәр` | `iiqadär` | `niqadär` | Бу отчетны тикшерү иикадәр киң күләмдә үткәрелсә, редколлегиянең яңа составының эше шул кадәр җиңел |
| [9868 · 4](../batch-10/findings.tsv#L109) | sent_010230 | `халыкнҢ` | `xalıqnÑ` | `xalıqnıñ` | Инвалидлар белән беррәттән, халыкнҢ аз мобильле төркемнәренә сәламәтлекләрен вакытлыча бозып гражданнар, өлк |
| [9888 · 25](../batch-10/findings.tsv#L111) | sent_010250 | `үз-үзенңе` | `üz-üzenñe` | `üz-üzeñne` | рга өйрәтү; юл билгеләрен таный һәм әйтеп бирә белүләренә ирешү; сәхнәдә үз-үзенңе дөрес тотарга, рольгә кереп уйнарга өйрәтү; иҗади мөмкинлекләрен, сәләтл |

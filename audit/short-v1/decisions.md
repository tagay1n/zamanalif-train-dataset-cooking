# Short extension review

We reviewed ten batches of 1,000 texts in physical order, covering 80,444 source word occurrences before corrections. Add 28,841 to a short row number for its combined export position. [Release verification](release.json) · [Approved edits](release-edits.tsv)

The review used the spelling rules and exceptions in the [dataset card](../../DATASET_CARD.md). The passages below explain choices that may recur during error analysis. The near-duplicate check kept all 10,000 rows. For example, `sent_032692` and `sent_039220` have different source spellings Йә and Я and differ in punctuation. Both interjections give Yä.

The final spot check covered 120 short texts and 30 original texts, with 919 and 1,256 source words respectively. No clear new conversion errors were found. This was the same reviewer. It does not establish equal accuracy. To reproduce the samples, sort each group by ascending SHA-256 of the UTF-8 string `post-J17-v1:` followed by the sentence ID. Use the first 120 or 30 IDs respectively.

## C06 · Abbreviations

| Cyrillic | Zamanalif | Use |
|---|---|---|
| `(кс)` | `(qs)` | After the names of Sufi masters in `sent_031453` and `sent_037521`, the [source list, p. 126](https://kpfu.ru/portal/docs/F2053788460/3.pdf#page=126) expands the initials as *коддисә сиррух*. Keep both letters lowercase and preserve the parentheses. Administrative identifiers such as `10-132/кс` in `sent_014417` retain `/ks`. |

## C08 · Personal names

The Tatar given name in `Васил Шәйхразыев` takes `Wasil` (§31). In `sent_034869` the report on the Kostov trial identifies [Vasil Ivanovski](https://en.macedonism.org/Macedonian-Encyclopedia/ivanovski-vasil/). The Slavic name takes `Vasil` (§30), giving `Васил Ивановский → Vasil İvanovskiy`. Compare `Василь Коларов → Vasilʼ Kolarov` in `sent_032284`, where the printed soft sign is preserved.

## C09 · Softness before a consonant

In `sent_034383`, `израильлеләр → izrailʼlelär` retains the softness mark before `-le` under §57(b). [Azatlıq in 2003](https://www.azatliq.org/a/809503.html) used `izrail'le`. In `sent_010897` and `sent_039387` the printed form `исраиллеләргә → israillelärgä` lacks the soft sign and uses с.

## C12 · Context and printed vowels

The ship noun `кораб → korab` (§10) retains its initial consonant in the variant `караблары → karabları` and `карабларын → karabların`. Preserve the printed а. Verbal `караб → qarab` keeps q.

In `sent_030326`, the technical context supports `йозак контролеры → yozaq kontrolerı` with the printed single л. This uncertain reading applies to this occurrence alone. The human inspectors in `sent_009121` and `sent_012425` keep `kontrolyorı`.

## J01 · Mixed institutional and commercial terms

In `sent_036335`, `Духовное собрание мәхкәмәсенең` gives `Duxovnoye sobranie mäxkämäseneñ`. Compare the complete Russian name `«Духовное собрание магометанского закона»` with `sobraniye` in `sent_038042`. The mixed phrases in `sent_037999` and `sent_038323` have Tatar constructions and Russian adjectives that lack agreement with the neuter nouns. Use `predlojenie` and `upravlenie` there. The Russian institutional name in `sent_030338` retains `upravleniye`.

## J02 · Readings of е

The [reviewed occurrences](release-edits.tsv) use `Расторгуев → Rastorguyev` alongside `Бушуев → Buşuyev`. The [pronunciation entry](https://ru.wiktionary.org/wiki/Расторгуев) allows a glide. The possessive in `ат сбруе → at sbruyı` follows the back-vowel suffixes of `сбруйлары → sbruyları` (§58, compare §76 note 6, `Rossiä Geroyı`). The Kazan diocese uses `Епархия → Yıparxiä` alongside `Епархиясе → Yıparxiäse`. Both occurrences of `гүелдәү → güeldäw` retain the existing reading pending evidence of a glide.

## J03 · Hamza in historical loans

The [seven approved occurrences](release-edits.tsv) follow the historical hamza decision under §35. The [Tatarstan Academy edition of Хувайда, p. 62](https://www.antat.ru/ru/iyli/publishing/book/2017/Хувайда-2017.pdf#page=62) prints `халаикълар`, supporting q in `халаиклар → xalaʼiqlar`. Arabic [خلائق](https://www.mashraba.org/roots/خلق) supplies the hamza position. Compare `гаҗаиб → ğacaʼib` and `гараиб → ğaraʼib` in the [Walters manuscript description](https://oauth.thedigitalwalters.org/Data/WaltersManuscripts/html/W652/description.html), and `маил → maʼil` meaning “inclined toward” in [Hans Wehr, p. 791](https://kutub.nur.nu/Arabic-Language/Hans-Wehr.pdf#page=791). These sources establish the historical forms. Pronunciation in spoken Tatar remains uncertain.

## J04 · A committee or council

The [12 occurrences](release-edits.tsv) share `häyʼät` (§35). In parallel descriptions of the editorial board of «Йолдыз», `һәйьәте` and `һәйәте` both give `häyʼäte`. The teachers’ council in `мөгаллимнәр һәйяте` also uses `häyʼäte`. The dative is `һәйәткә → häyʼätkä`. Arabic [هيئة](https://kutub.nur.nu/Arabic-Language/Hans-Wehr.pdf#page=882) and the marked spelling in `sent_002894` support the hamza. The [Milli Bayraq index, p. 163](https://www.tataroved.ru/publicat/books/MilliBayraq.pdf#page=163) also attests unmarked `häyäte` in Tatar Latin.

## J05 · Glides in names and historical terms

The [eight corrections](release-edits.tsv) use `Гәүһәриянең → Gäwhäriäneñ` alongside `Гәүһәр → Gäwhär` ([related names, p. 199](https://kpfu.ru/portal/docs/F1958501613/sbornik.Resp.Chteniya_2018.pdf#page=199)). The choice of `Нәүширван → Näwşirwan` follows comparable Tatar names by analogy (§31). The [mountain](https://saudipedia.com/en/ghar-thawr) in `sent_033569` gives `Саур → Sawr`, preserving the printed а alongside the [variant Сәүр](https://intertat.tatar/quran/structure/list/9-at-tauba-surase). The Afghan medal in `sent_001448` retains `Saur`. The [phonetic teaching method](https://ytb.gov.tr/haberler/milletinin-terakkisine-adanan-bir-omur-ismail-gaspirali) gives `саутия → sawtiä`.

## J06 · Written үв, ув and вв

The [reviewed month and Sufism terms](release-edits.tsv) distinguish the printed sequences in `Шәүвәл → Şäüwäl`, `тәсаувыф → täsauwıf`, `тасаувыф → tasauwıf` and `тәсаввыф → täsawwıf`. The Arabic forms of [Shawwal](https://islamansiklopedisi.org.tr/sevval) and [taṣawwuf](https://islamansiklopedisi.org.tr/tasavvuf) have doubled consonants. Our choice follows the written Tatar variants, as in `әүвәл → äüwäl`.

## J08 · G and Ğ

The [reviewed readings](release-edits.tsv) keep `гуннар → ğunnar` and `гуннарның → ğunnarnıñ` together for Attila’s Huns. For the prophet, `Гәйсә → Ğäysä` preserves both ә vowels while sharing its initial with [Ğaysä](https://www.trttatar.com/article/a044343623ca). In the prayer at `sent_037094`, `дәргяһ → därğäh` follows the Persian element in `караргяһы → qararğähı`. The Turkish publisher in `sent_002654` retains `Дәргяһ → Därgäh` ([Turkish Language Association](https://tdk.gov.tr/icerik/yazim-kurallari/duzeltme-isareti/)). The nickname `Галах → Ğalax` remains provisional.

## J09 · Given names in context

The [four changes and retained readings](release-edits.tsv) use `Альфред → Alfred` in the Tatar family contexts at short rows 108 and 822. [Azatlıq](https://www.azatliq.org/a/814180.html) uses `Älfred Xaliqov` without an apostrophe. We preserve the printed А in these sentences. Short row 4,879 (Бачурин) provisionally keeps `Alʼfred`, as do original rows 21,171 (Юркевич) and 26,607 (Розенберг). Use `Вәсил Быков → Väsil Bıkov` for the [Belarusian writer](https://www.rferl.org/a/1344035.html) and retain `Wäsil` for the reviewed Tatar names. The [Tatar Academy study, p. 45](https://www.antat.ru/tt/iyli/publishing/book/Хазиева-2018.pdf#page=45) distinguishes Latin-derived `Камилла → Kamilla` from Arabic-derived `Камилә → Qamilä`. Retain `Саимәнең → Saimäneñ`.

## J10 · Tatar and Kazakh surnames in Tatar prose

The [ten approved occurrences](release-edits.tsv) use medial `w` and final `v` in `Диваев → Diwayev` (§§30–31, 66). A [Bashkir study, p. 86](https://kitaptar.bashkort.org/storage/files/Арҙаҡлы%20башҡорттар.pdf#page=86) attests `Диуаев` for the scholar. The [judicial biography, p. 34](https://ta.kr.www.ssrf.ru/uploads/media/default/36413/Память%20о%20войне%2080%20лет.pdf#page=34) is a likely match for the nominee at short row 1,013, although the dates differ. The [name dictionary, p. 138](https://richfizh.chuvsu.ru/images/dokuments/Dictionary_%20Anthroponyms.pdf#page=138) suggests a connection to Курмыш. Keep written у in `Курмушевлар → Qurmuşevlar` and `Курмушов → Qurmuşov` (§§19–20).

The [Kazakh consulate](https://www.gov.kz/org/mfa-kazan/press/news/details/1312663?lang=kk) gives Ерлан Ысқақов. Preserve the printed initial И in `Искаков → İsqaqov` and use both q sounds. [Tatarica](https://tatarica.org/tat/razdely/istoriya/novejshee-vremya/personalii/bderzkov-gabdelhak-sfn-uly) identifies the chairman as Әбдерәзәков. In `Абдразяковка → Abdrazäkovqa` read я as ä while preserving the printed initial vowels and the dative -qa (§§33, 59, 66).

## J11 · The surname Камышев and evidence for omitted ё

The [two corrections](release-edits.tsv) use `Камышев → Kamışev` for Евгений Николаевич, the party organizer in Ибраһим Гази’s novel «Гади кешеләр» ([Казан утлары](https://kazanutlary.ru/j-archive/journal-materials/1969-11/realizm-yulynnan-1669036050)). In `sent_002216` an explicit discussion of Turkic names derived from plants supports `Qamışev` (§§19–20). Short row 4,940 retains `Başmaqov` because the accompanying surname Чугунов does not establish the instructor’s own reading. Retain `Konoplyov` for the foreman and `Novosyolov` for the [art student](https://kazanutlary.ru/images/uploads/ckeditor/pdf/5f1db0eabc836_1993_3.pdf#page=172) provisionally. Neither individual’s ё is confirmed by a dotted parallel.

## J12 · Gagauz and Chuvash cultural names

The [four changes](release-edits.tsv) preserve the attested Gagauz word `ava` in the ensemble’s title `Дүз ава → Düz ava` ([Comrat State University proceedings, p. 457](https://ibn.idsi.md/sites/default/files/imag_file/457-459_3.pdf#page=1)). The Tatar verb remains `ава → awa`. Use `Уяв → Uyaw`, `Уяв-2021 → Uyaw-2021` and `Уявы → Uyawı` for the Chuvash festival (§§30–31). The [historical transcription ujaw-günē](https://archive.nytud.hu/nyk/reg/021.pdf#page=38) and [Chuvash phonology manual, §1.22112](https://en.chuvash.org/wiki/PHONOLOGY%20%28CV%20Manual%29) support w. The manual leaves the exact articulation open.

## J13 · Kabul and the historical name Таракан

The [three corrections](release-edits.tsv) use `Кабулда → Kabulda` for the [Afghan capital](https://www.iranicaonline.org/articles/kabul/) and `Әл-Кабулидан → Äl-Kabulidan` in the reference to Утыз Имәни’s teacher. The [Marjani Institute of History, p. 104](https://bolgar.academy/uploads/files/2019/04/11/shagavievmardzhani_1554961384.pdf#page=104) identifies the teacher as being from Kabul. A [study of Sufism in Central Asia](https://www.aub.edu.lb/aubpress/PDF%20Embed%20Files/Mysticism%20and%20Ethics%20in%20Islam/Mysticism%20and%20Ethics%20in%20Islam_FULL.pdf#page=386) spells his name Fayḍ Khān Kābulī. Keep `кабул итү → qabul itü` (§§19–20). Short row 784 retains `Таракан → Tarakan` provisionally. The source also uses Төмән-Таракан and Тмутараканьское княжество. The historical pronunciation remains uncertain.

## J14 · Personal names in translated and historical passages

The [two corrections](release-edits.tsv) use `Туек → Tuek` for both [Esmar and Staban Tuek](https://www.litcharts.com/lit/dune/characters) under the attested Latin spelling decision. Retain `Канның → Qannıñ` for the Tuvan scholar. The [published byline Kan](https://nit.tuva.asia/nit/en/article/download/94/437/419#page=1) leaves the consonant open. [Tuvan phonology](https://cohenpr-xpf.github.io/XPF/conv_resources/info/tyv.html) supports q before a back vowel, although the individual pronunciation is unconfirmed. The author of short row 4,891 repeatedly writes Әскәр-Аскал for a khagan. Retain `Asqal` there and `Askolʼd` for the two occurrences of Аскольд.

## J15 · Kryashen holiday, Russian wording and the SI unit mol

The [five corrections](release-edits.tsv) use `Покрау → Pokraw` for the feast, following the [study of Kryashen terms for seasonal traditions](https://www.xn--tdktrkdnyas-whbd06e.gov.tr/tam-metin/959/tur). Keep `Покров соборы → Pokrov soborı`. In the complete Russian rank `купец второй гильдии`, use `kupets`, while mixed and Tatar phrases retain `kupes` (§37). The [Russian original, p. 174](https://www.marxists.org/russkij/lenin/lcw/sochinenija-2-ye-izdaniye/sochinenijat13.pdf#page=174) supports `караул → karaul` for the cry of alarm. The written Tatar `каравыл` retains `qarawıl`. Use the [SI symbol mol](https://www.bipm.org/en/si-base-units/mole) in `10 моль → 10 mol` as in `кДж/моль → kJ/mol`. Retain `мольләрен → molʼlären` for the inflected noun and `Моль → Molʼ` for the town.

## J16 · The consonant in a stem with an OCR vowel error

The [eight corrections](release-edits.tsv) preserve every printed vowel. In `нечка → neçka`, `кирак → kirak` and `шикор → şikor`, context establishes the k of `нечкә`, `кирәк` and `шикәр` (§§19–20). Thin pipes, fine strokes, a fine sieve and delicate feelings all use the same adjective. Both the recipe and the sugar beet example identify the sugar stem. Compare `курсәтә → kursätä` and `гаскорләре → ğaskorläre`. These decisions apply to the identified stems only.

## J17 · Repairs in both scripts

[Six approved source repairs](release-edits.tsv) restore `саңак → sañaq`, `тирән → tirän`, `компьютер → kompyuter`, `нурга → nurğa` and `Ерактан → Yıraqtan`, and reconstruct the clause at short row 2,208. [Evidence and qualifications](J17-evidence.md) include a second copy of the passage at row 8,571. In row 2,208 the proposed reading `кабызучылар нәкъ менә` and `уңае белән` follows a parallel Russian text and Tatar usage. This is an approved editorial inference. The repair adds one word without changing the length bucket.

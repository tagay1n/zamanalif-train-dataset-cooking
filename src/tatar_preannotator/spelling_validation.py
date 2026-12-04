from __future__ import annotations

from collections.abc import Mapping
import unicodedata

from .conversion import (
    CYRILLIC_LETTER_REFERENCES,
    Choice,
    RULES,
    ZAMANALIF_APOSTROPHE,
    parse_dsl,
)
from .iya import compact_stem_iya, stem_iya_slots
from .word_export import (
    CYRILLIC_RE,
    _char_conversion,
    _guess_hyphen_part_label,
    _surname_sequence_conversion,
    conversion_branches,
    convert_for_annotation,
    normalize_word,
)


WORD_SPELLING_EXCEPTIONS = {
    # Historical Tatar titles use the glide-free reading also written саләт.
    "салят": {"salät"},
    # Keep the loanword or name stem before a reviewed Tatar dative -qa.
    "актка": {"aktqa"},
    "банкка": {"bankqa"},
    "блокка": {"blokqa"},
    "бракка": {"brakqa"},
    "валерьевичка": {"valeryeviçqa"},
    "водопроводка": {"vodoprovodqa"},
    "врачка": {"vraçqa"},
    "вукадиновичка": {"vukadinoviçqa"},
    "гюисманска": {"gyuismansqa"},
    "закладка": {"zakladqa"},
    "кантка": {"kantqa"},
    "курска": {"kursqa"},
    "максатка-коммунизмга": {"maqsatqa-kommunizmğa"},
    "счетка": {"sçotqa"},
    "танкка": {"tankqa"},
    "учетка": {"uçyotqa"},
    "шкафка": {"şkafqa"},
    # Tatar -lıq keeps q when attached to a loanword stem.
    "активлыкларын": {"aktivlıqların"},
    "гражданлыкны": {"grajdanlıqnı"},
    "законлылыкны": {"zakonlılıqnı"},
    "инвалидлыклары": {"invalidlıqları"},
    "командалыкны": {"komandalıqnı"},
    "конкурентлыкны": {"konkurentlıqnı"},
    "конкурентлыкның": {"konkurentlıqnıñ"},
    "товарлыклы-сөтчелек": {"tovarlıqlı-sötçelek"},
    "чиновниклыкның": {"çinovniklıqnıñ"},
    # Reviewed forms retain the Tatar verbal suffix -law before other endings.
    "блокадалауны": {"blokadalawnı"},
    "блокировкалауны": {"blokirovkalawnı"},
    "блоклаудан": {"bloklawdan"},
    "блоклауны": {"bloklawnı"},
    "елаучыны": {"yelawçını"},
    "комплектлауны": {"komplektlawnı"},
    "комплектлаучы": {"komplektlawçı"},
    "корректировкалауга": {"korrektirovkalawğa"},
    "кронировкалауга": {"kronirovkalawğa"},
    "кронлауга": {"kronlawğa"},
    "пропагандалауга": {"propagandalawğa"},
    "пропагандалауда": {"propagandalawda"},
    "пропагандалаумы": {"propagandalawmı"},
    "пропагандалауны": {"propagandalawnı"},
    "пропагандалауның": {"propagandalawnıñ"},
    "пропагандалаучы": {"propagandalawçı"},
    "пропагандалаучылар": {"propagandalawçılar"},
    "профилактикалауга": {"profilaktikalawğa"},
    "профилактикалауда": {"profilaktikalawda"},
    "профилактикалауның": {"profilaktikalawnıñ"},
    "резервлаудан": {"rezervlawdan"},
    "страховкалаучыга": {"straxovkalawçığa"},
    "транспортировкалауны": {"transportirovkalawnı"},
    "характерлаучы": {"xarakterlawçı"},
    # Calendar uses of December follow the draft spelling.
    "декабр": {"dekäbr"},
    "декабре": {"dekäbre"},
    "декабрен": {"dekäbren"},
    "декабрена": {"dekäbrena"},
    "декабренда": {"dekäbrenda"},
    "декабрендэге": {"dekäbrendege"},
    "декабрендә": {"dekäbrendä"},
    "декабрендәге": {"dekäbrendäge"},
    "декабреннан": {"dekäbrennan"},
    "декабреннән": {"dekäbrennän"},
    "декабренә": {"dekäbrenä"},
    "декабрь": {"dekäbr"},
    "декабрьга": {"dekäbrğa"},
    "декабрьгә": {"dekäbrgä"},
    "декабрьда": {"dekäbrda"},
    "декабрьдан": {"dekäbrdan"},
    "декабрьдә": {"dekäbrdä"},
    "декабрьдән": {"dekäbrdän"},
    "декабрьне": {"dekäbrne"},
    # Calendar uses of November follow the draft spelling.
    "ноябре": {"noyäbre"},
    "ноябрена": {"noyäbrena"},
    "ноябренда": {"noyäbrenda"},
    "ноябрендагы": {"noyäbrendağı"},
    "ноябрендге": {"noyäbrendge"},
    "ноябрендеге": {"noyäbrendege"},
    "ноябрендэ": {"noyäbrende"},
    "ноябрендэге": {"noyäbrendege"},
    "ноябрендә": {"noyäbrendä"},
    "ноябрендәг": {"noyäbrendäg"},
    "ноябрендәге": {"noyäbrendäge"},
    "ноябренең": {"noyäbreneñ"},
    "ноябреннән": {"noyäbrennän"},
    "ноябренә": {"noyäbrenä"},
    "ноябрь": {"noyäbr"},
    "ноябрь-декабрь": {"noyäbr-dekäbr"},
    "ноябрь-март": {"noyäbr-mart"},
    "ноябрьга": {"noyäbrğa"},
    "ноябрьгача": {"noyäbrğaça"},
    "ноябрьгә": {"noyäbrgä"},
    "ноябрьда": {"noyäbrda"},
    "ноябрьдан": {"noyäbrdan"},
    "ноябрьдә": {"noyäbrdä"},
    "ноябрьдәге": {"noyäbrdäge"},
    "ноябрьдән": {"noyäbrdän"},
    "ноябрьнең": {"noyäbrneñ"},
    # Calendar uses of October follow the draft spelling.
    "октябре": {"oktäbre"},
    "октябрена": {"oktäbrena"},
    "октябренда": {"oktäbrenda"},
    "октябрендагы": {"oktäbrendağı"},
    "октябрендә": {"oktäbrendä"},
    "октябрендәге": {"oktäbrendäge"},
    "октябреннан": {"oktäbrennan"},
    "октябреннән": {"oktäbrennän"},
    "октябренә": {"oktäbrenä"},
    "октябренәге": {"oktäbrenäge"},
    "октябрь": {"oktäbr"},
    "октябрьга": {"oktäbrğa"},
    "октябрьгә": {"oktäbrgä"},
    "октябрьда": {"oktäbrda"},
    "октябрьдан": {"oktäbrdan"},
    "октябрьдә": {"oktäbrdä"},
    "октябрьдән": {"oktäbrdän"},
    # Preserve the written hyphens in month ranges.
    "август-сентябрь": {"avgust-sentäbr"},
    "сентябрь-октябрь": {"sentäbr-oktäbr"},
    "февраль-октябрь": {"fevralʼ-oktäbr"},
    # Keep the written endings in these reviewed July forms.
    "июльга": {"iyülga"},
    "июльго": {"iyülgo"},
    "июлендәге152-фз": {"iyülendäge152-fz"},
    # Reviewed June forms use iyün and retain their written endings.
    "июнь-августы": {"iyün-avgustı"},
    "июньенә": {"iyünenä"},
    # January uses the draft's i and retains the written glide.
    "гыйнвар": {"ğiynwar"},
    "гыйнвар-февраль": {"ğiynwar-fevralʼ"},
    "гыйнварга": {"ğiynwarğa"},
    "гыйнварда": {"ğiynwarda"},
    "гыйнвардагы": {"ğiynwardağı"},
    "гыйнвардан": {"ğiynwardan"},
    "гыйнваредәге": {"ğiynwaredäge"},
    "гыйнварена": {"ğiynwarena"},
    "гыйнварендагы": {"ğiynwarendağı", "31ğiynwarendağı"},
    "гыйнварендә": {"ğiynwarendä"},
    "гыйнварендәге": {"ğiynwarendäge"},
    "гыйнвареннән": {"ğiynwarennän"},
    "гыйнваренә": {"ğiynwarenä"},
    "гыйнвары": {"ğiynwarı"},
    "гыйнварына": {"ğiynwarına"},
    "гыйнварында": {"ğiynwarında"},
    "гыйнварындагы": {"ğiynwarındağı"},
    "гыйнварыннан": {"ğiynwarınnan"},
    "гыйнварынын": {"ğiynwarının"},
    "гыйнварының": {"ğiynwarınıñ"},
    # The Arabic loan голяма has a glide-free lä, as in голәма.
    "галим-голямаларның": {"ğalim-ğolämalarnıñ"},
    "голяма": {"ğoläma"},
    "голямаларының": {"ğolämalarınıñ"},
    "голямасының": {"ğolämasınıñ"},
    "голямәләре": {"ğolämäläre"},
    # Both Cyrillic spellings of the calligrapher's name use the stem Näqqaş.
    "нәккаш": {"näqqaş"},
    "нәккашның": {"näqqaşnıñ"},
    "нәккашка": {"näqqaşqa"},
    # Reviewed names that preserve the consonant-softness mark.
    "аксельродныкы": {"akselʼrodnıqı"},
    "герольдовичка": {"gerolʼdoviçqa"},
    "ельня": {"yelʼnya"},
    "ельцов": {"yelʼtsov"},
    "ельцовага": {"yelʼtsovağa"},
    "кульма": {"qulʼma"},
    "ланген-ельс": {"langen-elʼs"},
    "мельников-печерский": {"melʼnikov-peçyorskiy"},
    "могилев-подольский": {"mogilyov-podolʼskiy"},
    "чепкас-ильмет": {"çepkas-ılʼmet"},
    # Preserve the reviewed ё reading in the first part and the yi glide in the second.
    "сущевско-марьинский": {"suşçyovsko-maryinskiy"},
    # Reviewed personal names that omit the non-separating soft sign.
    "маркс-энгельс": {"marks-engels"},
    "энгельскә": {"engelska"},
    "голль": {"goll"},
    "голльга": {"gollğa"},
    "гыйльфанович": {"ğıylfanoviç"},
    "маркс-энгельс-ленин": {"marks-engels-lenin"},
    # Reviewed names whose existing stem or Tatar ending also differs from the automatic spelling.
    "аквильяновка": {"Akvilyanovqa"},
    "афанасьевның": {"Afanasyevnıñ"},
    "вальянның": {"Valyannıñ"},
    "васильевичның": {"Vasilyeviçnıñ"},
    "васильевнаның": {"Vasilyevnanıñ"},
    "васильевның": {"Vasilyevnıñ"},
    "васильевкаавыл": {"vasilyevkaawıl"},
    "вильямсларның": {"Vilyamslarnıñ"},
    "вильямсның": {"Vilyamsnıñ"},
    "вьетнамның": {"vyetnamnıñ"},
    "воробьев": {"Vorobyov"},
    "воробьева": {"Vorobyova"},
    "воробьевка": {"vorobyovka"},
    "гакыйльевич": {"Ğaqıylyeviç"},
    "дементьевның": {"Dementyevnıñ"},
    "дьяконовның": {"Dyakonovnıñ"},
    "евгеньевнаның": {"Yevgenyevnanıñ"},
    "егорьевск": {"yegoryevsk"},
    "ельяново": {"yelyanovo"},
    "ефросинья": {"Yefrosinya"},
    "закавказьедә": {"zakavkazyedä"},
    "зиновьевка": {"Zinovyevqa"},
    "зиновьевның": {"Zinovyevnıñ"},
    "игнатьевка": {"İgnatyevqa"},
    "касьяновка": {"Kasyanovqa"},
    "киньябулатовның": {"Kinyabulatovnıñ"},
    "кривозерье": {"krivozyorye"},
    "лаврентьеваның": {"Lavrentyevanıñ"},
    "муравьев": {"Muravyov"},
    "муравьеваны": {"Muravyovanı"},
    "потасьевның": {"Potasyevnıñ"},
    "соловьев": {"Solovyov"},
    "соловьева": {"Solovyova"},
    "соловьеваның": {"Solovyovanıñ"},
    "ульяновның": {"ULYANOVnıñ"},
    "щекутьевка": {"Şçekutyevqa"},
    # Reviewed borrowed place names and their Tatar forms.
    "енакиево": {"yenakievo"},
    "ригага": {"rigağa"},
    "ригадагы": {"rigadağı"},
    # Reviewed borrowed stems with Tatar endings.
    "архиепископка": {"arxiepiskopqa"},
    "командованиелыгындагы": {"komandovanielığındağı"},
    "задание-графигын": {"zadanie-grafigın"},
    "герцог": {"gersog"},
    "дворецкий": {"dvoreskiy"},
    "турецки": {"tureski"},
    "долгунец": {"dolgunes"},
    "чернорезец": {"çernorezes"},
    "жрец": {"jres"},
    "чудотворец": {"çudotvores"},
    "щипцы": {"şçipsı"},
    "закольцовка": {"zakolʼsovka"},
    "цена": {"sena"},
    "францийәгә": {"fransiyägä"},
    "овцеводческая": {"ovsevodçeskaya"},
    "оцинкланган": {"osinklanğan"},
    "доксициклин": {"doksisiklin"},
    "европоцентризм": {"yevroposentrizm"},
    "педоцентристик": {"pedosentristik"},
    "децентрализация": {"desentralizatsiä"},
    "академцентр": {"akademsentr"},
    "камгэсстройцентр": {"kamgesstroysentr"},
    "камгэс-стройцентр": {"kamges-stroysentr"},
    "геоцентр": {"geosentr"},
    "энергоцентр": {"energosentr"},
    "цельной": {"selʼnoy"},
    "целевом": {"selevom"},
    "оценками": {"osenkami"},
    "автомобиль-мотоциклет": {"avtomobilʼ-motosiklet"},
    "мотоцикл": {"motosikl"},
    "мотоциклда": {"motosiklda"},
    "мотоциклет": {"motosiklet"},
    "мотоциклистлар": {"motosiklistlar"},
    "мотоциклистларының": {"motosiklistlarınıñ"},
    "мотоцикллар": {"motosikllar"},
    "мотоциклны": {"motosiklnı"},
    "мотоциклчылар": {"motosiklçılar"},
    "мотоциклчыларның": {"motosiklçılarnıñ"},
    "мотоциклы": {"motosiklı"},
    "мотоциклын": {"motosiklın"},
    "актер": {"aktyor"},
    "зачет": {"zaçyot"},
    "зачет-ларга": {"zaçyot-larğa"},
    "курьез": {"kuryoz"},
    "вертолет": {"vertolyot"},
    "пугачев": {"pugaçyov"},
    "потемкин": {"potyomkin"},
    "чебышев": {"çebışyov"},
    "гумилев": {"gumilyov"},
    "могилев": {"mogilyov"},
    "зуев": {"zuyev"},
    "зуева": {"zuyeva"},
    "зуево": {"zuyevo"},
    "валуев": {"valuyev"},
    "зулуев": {"zuluyev"},
    "зулуевның": {"zuluyevnıñ"},
    "гафуев": {"ğafuyev"},
    "федоровский": {"fyodorovskiy"},
    "алешкин-саплыкск": {"alyoşkin-saplıksk"},
    "алешкин-саплыкның": {"alyoşkin-saplıqnıñ"},
    "хрущев": {"xruşçyov"},
    "хрущевка": {"xruşçyovqa"},
    "хрущевны": {"xruşçyovnı"},
    "хрущевның": {"xruşçyovnıñ"},
    "гнездышко": {"gnyozdışko"},
    "царевококшайск": {"tsaryovokokşaysk"},
    "царевококшайскидан": {"tsaryovokokşayskidan"},
    "царевококшайскийда": {"tsaryovokokşayskiyda"},
    "варкләд-бодья": {"varkläd-bodya"},
    "ниһаять": {"nihayät"},
    "берьюлы": {"beryulı"},
    "камага": {"kamağa"},
    "камадагы": {"kamadağı"},
    "сәгыйровның": {"säğıyrovnıñ"},
    "культура-агарту": {"kulʼtura-ağartu"},
    "проекцион": {"proeksion"},
    "реконструкцияләүгә": {"rekonstruksiäläwgä"},
    # Russian plural case endings retained in quotations and mixed text.
    "взаимодействиям": {"vzaimodeystviyam"},
    "изречениям": {"izreçeniyam"},
    "коммуникациям": {"kommunikatsiyam"},
    "насаждениям": {"nasajdeniyam"},
    "преданиям": {"predaniyam"},
    "проявлениям": {"proyavleniyam"},
    "отличиях": {"otliçiyax"},
    "подразделениях": {"podrazdeleniyax"},
    "приложениями": {"prilojeniyami"},
    "приложениях": {"prilojeniyax"},
    "сочетаниях": {"soçetaniyax"},
    "страданиях-нужде": {"stradaniyax-nujde"},
    "казый-судья": {"qazıy-sudʼya"},
    "түрә-чиновникларның": {"türä-çinovniklarnıñ"},
    "социаль-икътисади": {"sotsialʼ-iqtisadi"},
    "социаль-икътисадый": {"sotsialʼ-iqtisadıy"},
    "торак-коммуналь": {"toraq-kommunalʼ"},
    "галимовалардан": {"ğalimovalardan"},
    "галимовка": {"ğalimovqa"},
    "галимҗанованың": {"ğalimcanovanıñ"},
    "гафиятовка": {"ğafiätovqa"},
    "мордовия": {"mordoviä"},
    "крым": {"qırım"},
    "ауропаныкы": {"awropanıqı"},
    "егоров": {"yegorov"},
    # Reviewed initialisms retain their Latin stems in inflected forms.
    "егиссо": {"EGISSO"},
    "егиссога": {"EGISSOğa"},
    "егиста": {"EGISTa"},
    "егрип": {"EGRIP"},
    "егрипка": {"EGRIPqa"},
    "егриптан": {"EGRIPtan"},
    "егрн": {"EGRN"},
    "егрнда": {"EGRNda"},
    "егрннан": {"EGRNnan"},
    "егрп": {"EGRP"},
    "егрп-да": {"EGRP-da"},
    "егрп-дан": {"EGRP-dan"},
    "егрпта": {"EGRPta"},
    "егрптан": {"EGRPtan"},
    "егрюл": {"EGRUL"},
    "егрюлга": {"EGRULğa"},
    "егрюлдан": {"EGRULdan"},
    "епгу": {"EPGU"},
    "епгуда": {"EPGUda"},
    "таба-егиссо": {"taba-EGISSO"},
    "елаз": {"ElAZ"},
    "елазның": {"ElAZnıñ"},
    "юнеско": {"UNESCO"},
    "юнесконың": {"UNESCOnıñ"},
    "д'артаньян": {"d'artanyan"},
    "д'артаньянның": {"d'artanyannıñ"},
    "гайб": {"ğayb"},
    "гаяз": {"ğayaz"},
    "гаязга": {"ğayazğa"},
    "гаязны": {"ğayaznı"},
    "гаязның": {"ğayaznıñ"},
    "гаязов": {"ğayazov"},
    "гаязова": {"ğayazova"},
    "гаязованың": {"ğayazovanıñ"},
    "гаязович": {"ğayazoviç"},
    "гаяр": {"ğayar"},
    "гаярь": {"ğayär"},
    "гаярьләренең": {"ğayärläreneñ"},
    "гаят": {"ğayät"},
    "гаять": {"ğayät"},
    "гаятьтән": {"ğayättän"},
    # Reviewed forms with a Russian ё reading when the source prints е.
    "наемщик": {"nayomşçik"},
    "поднаемга": {"podnayomğa"},
    "заем": {"zayom"},
    "заемга": {"zayomğa"},
    "заемнан": {"zayomnan"},
    "заемнар": {"zayomnar"},
    "заемнардан": {"zayomnardan"},
    "заемнарны": {"zayomnarnı"},
    "заемнарның": {"zayomnarnıñ"},
    "заемнары": {"zayomnarı"},
    "заемнарына": {"zayomnarına"},
    "заемнарыннан": {"zayomnarınnan"},
    "заемнарының": {"zayomnarınıñ"},
    "заемны": {"zayomnı"},
    "заемның": {"zayomnıñ"},
    "заемчы": {"zayomçı"},
    "заемчылар": {"zayomçılar"},
    "заемщик": {"zayomşçik"},
    "заемщиклар": {"zayomşçiklar"},
    "заемщикларга": {"zayomşçiklarğa"},
    "заемщикның": {"zayomşçiknıñ"},
    "заемы": {"zayomı"},
    "заемын": {"zayomın"},
    "заемына": {"zayomına"},
    "заемынын": {"zayomının"},
    "заемының": {"zayomınıñ"},
    # Restore the documented ё reading in the given name and patronymic.
    "федор": {"fyodor"},
    "федорович": {"fyodoroviç"},
    "корьән": {"qorʼän"},
    "корьәнгә": {"qorʼängä"},
    "корьәндә": {"qorʼändä"},
    "тукаевага": {"tuqayevağa"},
    "тукаевка": {"tuqayevqa"},
    "тукаевларның": {"tuqayevlarnıñ"},
    # The reviewed surname uses the local stem Киндәш.
    "киндяшева": {"kindäşeva"},
    # Keep ğ in the name stem and v in the patronymic ending.
    "минегазизович": {"mineğazizoviç"},
    "градуска": {"gradusqa"},
    "проектируемых": {"proektiruyemıx"},
    "проектлаганда": {"proektlağanda"},
    "нормативка": {"normativqa"},
    "проектка": {"proektqa"},
    "окладка": {"okladqa"},
    "документка": {"dokumentqa"},
    "хәкыйкәт": {"xäqıyqät"},
    "хәкыйкәтнең": {"xäqıyqätneñ"},
    "фәүкылгадә": {"fäüqılğadä"},
    "фәүкыльгадә": {"fäüqılğadä"},
    "тәсаувыр": {"täsauwır"},
    "тәсаувыф": {"täsauwıf"},
    "мəгарифен": {"mäğarifen"},
    "мөстəкыйль": {"möstäqıyl"},
    "игтибарлыкларын": {"iğtibarlıqların"},
    "игьтибар": {"iğtibar"},
    "игьтибарны": {"iğtibarnı"},
    "диккатъ": {"diqqat"},
    "диккать": {"diqqat"},
    "еглавы": {"yığlawı"},
    "еглаучыларны": {"yığlawçılarnı"},
    "жаек": {"jayıq"},
    "жаек-идел": {"jayıq-idel"},
    "жаекка": {"jayıqqa"},
    "җаекка": {"cayıqqa"},
    "җаектагы": {"cayıqtağı"},
    "хосусыятьләре": {"xosusıyätläre"},
    "жөнгыятьне": {"jönğıyätne"},
    "муаффәкыятьсез": {"muaffäqıyätsez"},
    "табигыят": {"tabiğıyät"},
    "кярханәләрен": {"qärxanälären"},
    "гаптерәүф": {"ğapteräüf"},
    "гауни": {"ğauni"},
    "калямне": {"kalämne"},
    "тәгаля": {"täğalä"},
    "әбел-галя": {"äbel-ğalä"},
    "мүгькыйл": {"müğqıyl"},
    "мәгьсуд": {"mäğsud"},
    "рафигь": {"rafiğ"},
    "кагидәләрен": {"qağidälären"},
    "кагидәсен": {"qağidäsen"},
    "ниязкол": {"niyazqol"},
    "ниязколый": {"niyazqolıy"},
    "ниязкулидан": {"niyazqulidan"},
    "саеккан": {"sayıqqan"},
    "әгъгләмовның": {"äğğlämovnıñ"},
    "эсләкавыл": {"esläkawıl"},
    "үрнәкавыл": {"ürnäkawıl"},
    "әгууҙү": {"äğuuzü"},
    "кошкиавыл": {"koşkiawıl"},
    "кирәкяраклары": {"kiräkyaraqları"},
    "сергачка": {"sergaçqa"},
    "хокуки": {"xoquqi"},
    "илялова": {"ilälova"},
    "мөляеманә": {"möläyemanä"},
    "мәрьям": {"märyäm"},
    "мәрьямбану": {"märyämbanu"},
    "мәүликов": {"mäwlikov"},
    "галимзянов": {"ğalimzyanov"},
    "иштиряков": {"iştiräkov"},
    "мияу-мияу": {"miyaw-miyaw"},
    "гатауллинның": {"ğataullinnıñ"},
    "гафиятуллин": {"ğafiyatullin"},
    "гафиятуллиннан": {"ğafiyatullinnan"},
    "корганбековның": {"qorğanbekovnıñ"},
    "доерфер": {"doerfer"},
    "кадаʻүк": {"qadaʼük"},
    "әсʻәлүкә": {"äsʼälükä"},
    "җәләʻә": {"cäläʼä"},
    # Retain hamza in identifiable source variants and printed breaks.
    "гәэмин": {"gäʼmin"},
    "тәэ-мин": {"täʼ-min"},
    "мәсьә-ләдә": {"mäsʼä-lädä"},
    "мәсьәлсенә": {"mäsʼälsenä"},
    "масьолалере": {"masʼolalere"},
    "мосьэлэлэрен": {"mosʼeleleren"},
    "мосьоләләрен": {"mosʼolälären"},
    # The original book titles establish these hamza positions.
    "маэөз": {"maʼöz"},
    "фәридатилгыйшәэи": {"färidatilğıyşäʼi"},
    "миръател-әхлак": {"mirʼatel-äxlaq"},
    # The Arabic originals confirm hamza in these quotations and names.
    "зәәъикат": {"zääʼiqat"},
    "ләһүәлбәләъүл": {"lähüälbäläʼül"},
    "луэйи": {"luʼeyi"},
    "люьлюьә": {"lyuʼlyuʼä"},
    "сәг.кадәр": {"säğ.qadär"},
    "с-алынган": {"c-alınğan"},
    "сәнгатьҝә": {"sänğatkä"},
    "дәгваларын": {"däğwaların"},
    "мөстәкыйльлегебезне": {"möstäqıyllegebezne"},
    "тирәякта": {"tiräyaqta"},
    "карамас-пельга": {"qaramas-pelʼga"},
    "баржы-пельга": {"barjı-pelʼga"},
    # Reviewed surnames with -ayev or -ıyev and their written endings.
    "гыймаев": {"ğıymayev"},
    "дәүләтбаев": {"däwlätbayev"},
    "кавыев": {"qawıyev"},
    "капкаев": {"qapqayev"},
    "капкаевның": {"qapqayevnıñ"},
    "кашаева": {"qaşayeva"},
    "кашаев": {"qaşayev"},
    "кашаевлар": {"qaşayevlar"},
    "кашаповага": {"qaşapovağa"},
    "кашаповка": {"qaşapovqa"},
    "конанбаевның": {"qonanbayevnıñ"},
    "котлыбаевны": {"qotlıbayevnı"},
    "кушкумбаев": {"quşqumbayev"},
    "кыргызбаевлар": {"qırğızbayevlar"},
    "сагынбаева": {"sağınbayeva"},
    "сибгаева": {"sibğayeva"},
    "сәгыевләр": {"säğıyevlär"},
    "тимеркаев": {"timerqayev"},
    "туктабаевның": {"tuqtabayevnıñ"},
    "чубукаева": {"çubuqayeva"},
    "шагаева": {"şağayeva"},
    "җинаятьләренә": {"cinayätlärenä"},
    # This reviewed compound combines a Tatar stem with a Russian adjective.
    "жинаять-процессуаль": {"jinayät-protsessualʼ"},
    "галим-шәркыятче": {"ğalim-şärqıyätçe"},
    "шәркыять": {"şärqıyät"},
    "шәркыятьче": {"şärqıyätçe"},
    "шәркыятьчесе": {"şärqıyätçese"},
    # Reviewed Project 59 surnames with compact -iev and -ieva.
    "гарәфиева": {"ğaräfieva"},
    "гый-мадиева": {"ğıy-madieva"},
    "миннегалиев": {"minneğaliev"},
    "миңневолиев": {"miñnewoliev"},
    "миңневэлиева": {"miñnewelieva"},
    "муллагалиева": {"mullağalieva"},
    "р.ганиева": {"r.ğanieva"},
    "сәфәргалиев": {"säfärğaliev"},
    "туктиев": {"tuqtiev"},
    "ф.ә.ганиева": {"f.ä.ğanieva"},
    "шагалиев": {"şağaliev"},
    "шәйхелгалиев": {"şäyxelğaliev"},
    "әхмәтвәлиева": {"äxmätwälieva"},
    "әхмәтгалиев": {"äxmätğaliev"},
    # Project 59 surname reviews with an explicit glide in -еев/-еева.
    "галеев": {"ğaleyev"},
    "камбеева": {"qambeyeva"},
    "кыдыкеева": {"qıdıkeyeva"},
    "миргалеев": {"mirğaleyev"},
    # Reviewed surnames retaining v before the Tatar dative.
    "бигиевка": {"bigievqa"},
    "ганиевка": {"ğanievqa"},
    "енгалычевка": {"yınğalıçevqa"},
    "зәкиевка": {"zäkievqa"},
    "искәндәровка": {"iskändärovqa"},
    "кәримовка": {"kärimovqa"},
    "лаисовка": {"laisovqa"},
    "мингазиевка": {"minğazievqa"},
    "минзариповка": {"minzaripovqa"},
    "миннехановка": {"minnexanovqa"},
    "миңнегуловка": {"miñnegulovqa"},
    "гафуровка": {"ğafurovqa"},
    "гумеровның": {"ğumerovnıñ"},
    "газизованы": {"ğazizovanı"},
    "каһированың": {"qahirovanıñ"},
    "бикколовның": {"bikqolovnıñ"},
    "биккол(ов)лар": {"bikqol(ov)lar"},
    "мөхетдиновка": {"möxetdinovqa"},
    "мөхәммәтгалиевка": {"möxämmätğalievqa"},
    "нургалиевка": {"nurğalievqa"},
    "нургалиевкә": {"nurğalievkä"},
    "нуриевка": {"nurievqa"},
    "рафиковка": {"rafiqovqa"},
    "ризвановка": {"rizwanovqa"},
    "ситдыйковка": {"sitdıyqovqa"},
    "садыйковны": {"sadıyqovnı"},
    "садыйковага": {"sadıyqovağa"},
    "садыйкованың": {"sadıyqovanıñ"},
    "ситдыйкованың": {"sitdıyqovanıñ"},
    "борындыковның": {"borındıqovnıñ"},
    "рахманкуловның": {"raxmanqulovnıñ"},
    "сухово-кобылинның": {"suxovo-kobılinnıñ"},
    "кадыйровның": {"qadıyrovnıñ"},
    "сиразиевка": {"sirazievqa"},
    "солтанбековка": {"soltanbekovqa"},
    "сәлаховка": {"sälaxovqa"},
    "сәгъдиевкә": {"säğdievkä"},
    "терегуловка": {"teregulovqa"},
    "уразгилдиевка": {"urazgildievqa"},
    "фәрвазетдиновка": {"färwazetdinovqa"},
    "фәрраховка": {"färraxovqa"},
    "фәхртдиновка": {"fäxrtdinovqa"},
    "харисовка": {"xarisovqa"},
    "хаҗиевка": {"xacievqa"},
    "хисамовка": {"xisamovqa"},
    "хәбировка": {"xäbirovqa"},
    "хәйретдиновка": {"xäyretdinovqa"},
    "хәлимовка": {"xälimovqa"},
    "хәсәновка": {"xäsänovqa"},
    "шаһиевка": {"şahievqa"},
    "шәймиевка": {"şäymievqa"},
    "шәймәрдәновка": {"şäymärdänovqa"},
    "шәяхмәтовка": {"şäyäxmätovqa"},
    "юлашевка": {"yulaşevqa"},
    "җамалетдиновка": {"camaletdinovqa"},
    "җиһановка": {"cihanovqa"},
    "җәлиловка": {"cälilovqa"},
    "һадиевка": {"hadievqa"},
    "әминовка": {"äminovqa"},
    "әфләтуновка": {"äflätunovqa"},
    "әхметовка": {"äxmetovqa"},
    # Keep the written ый across the reviewed Ğıylman surname forms.
    "гыйльманов": {"ğıylmanov"},
    "гыйльманова": {"ğıylmanova"},
    "гыйльмановага": {"ğıylmanovağa"},
    "гыйльмановның": {"ğıylmanovnıñ"},
    # Reviewed Galiev family, patronymic, and dependent compound.
    "галиев": {"ğaliev"},
    "галиева": {"ğalieva"},
    "галиеваның": {"ğalievanıñ"},
    "галиевкә": {"ğalievkä"},
    "галиевлар": {"ğalievlar"},
    "галиевләр": {"ğalievlär"},
    "галиевләрнең": {"ğalievlärneñ"},
    "галиевне": {"ğalievne"},
    "галиевнең": {"ğalievneñ"},
    "галиевны": {"ğalievnı"},
    "галиевның": {"ğalievnıñ"},
    "галиевтан": {"ğalievtan"},
    "галиевич": {"ğalieviç"},
    "идрисов-галиев": {"idrisov-ğaliev"},
    # Reviewed patronymics with compact ie and retained v.
    "гафиевна": {"ğafievna"},
    "евлампиевич": {"yevlampieviç"},
    "излегалиевна": {"izleğalievna"},
    "нургалиевич": {"nurğalieviç"},
    # Reviewed surname forms with v before other Tatar endings.
    "галиәкбәрованың": {"ğaliäkbärovanıñ"},
    "галәветдиновага": {"ğaläwetdinovağa"},
    "газиевларга": {"ğazievlarğa"},
    "ганиевлар": {"ğanievlar"},
    "ганиевне": {"ğanievne"},
    "ганиевнең": {"ğanievneñ"},
    "ганиевның": {"ğanievnıñ"},
    "габделганиевның": {"ğabdelğanievnıñ"},
    "гариповага": {"ğaripovağa"},
    "гариповларга": {"ğaripovlarğa"},
    "гомәркәевнең": {"ğomärkäyevneñ"},
    "гыймазетдиновлар": {"ğıymazetdinovlar"},
    "гыйниятовның": {"ğıyniätovnıñ"},
    "зәкуановның": {"zäquanovnıñ"},
    "ильясовларның": {"ilyasovlarnıñ"},
    "исмәгыйлеваның": {"ismäğıylevanıñ"},
    "камалетдиновны": {"qamaletdinovnı"},
    "каһировларның": {"qahirovlarnıñ"},
    "кудашеваның": {"qudaşevanıñ"},
    "мингалимовның": {"minğalimovnıñ"},
    "мәүлиевлар": {"mäwlievlar"},
    "мөхәммәдьяровлар": {"möxämmädyarovlar"},
    "мөхәммәдьяровның": {"möxämmädyarovnıñ"},
    "нургалиевнең": {"nurğalievneñ"},
    "нургалиевның": {"nurğalievnıñ"},
    "рәкыйповның": {"räqıypovnıñ"},
    "рәхимкулованың": {"räximqulovanıñ"},
    "солтангалиевнең": {"soltanğalievneñ"},
    "солтангалиевчел": {"soltanğalievçel"},
    "солтангалиевчелек": {"soltanğalievçelek"},
    "сәгъдиеваның": {"säğdievanıñ"},
    "сәгъдиевне": {"säğdievne"},
    "сәгъдиевнең": {"säğdievneñ"},
    "сәгъдиевны": {"säğdievnı"},
    "в.г.шәйхразиевның": {"w.ğ.şäyxrazievnıñ"},
    "ф.ә.ганиевнең": {"f.ä.ğanievneñ"},
    "шәяхмәтовны": {"şäyäxmätovnı"},
    "ярмиеваны": {"yarmievanı"},
    "әгъләмовның": {"äğlämovnıñ"},
    "әхмәтгалиеваның": {"äxmätğalievanıñ"},
    # Project 59 number compounds with separately reviewed yıl/yul components.
    "дүртъюллык": {"dürtyullıq"},
    "жедееллыкта": {"jedeyıllıqta"},
    "жидееллык": {"jideyıllıq"},
    "жидееллыкның": {"jideyıllıqnıñ"},
    "икееллыгы": {"ikeyıllığı"},
    "икеюллыклары": {"ikeyullıqları"},
    "икеюллыкны": {"ikeyullıqnı"},
    "йөзъеллыкның": {"yözyıllıqnıñ"},
    "сигезьюллык": {"sigezyullıq"},
    "унъеллар": {"unyıllar"},
    "унъеллыгы": {"unyıllığı"},
    "унъеллыгында": {"unyıllığında"},
    "унъеллыгына": {"unyıllığına"},
    "унъеллык": {"unyıllıq"},
    "унъеллыкта": {"unyıllıqta"},
    "унъеллыктагы": {"unyıllıqtağı"},
    "җидееллык": {"cideyıllıq"},
    "җидееллыкны": {"cideyıllıqnı"},
    "җидееллыкның": {"cideyıllıqnıñ"},
    "җидееллыкта": {"cideyıllıqta"},
    # Reviewed loanword stems with the Tatar dative ending -qa.
    "аванска": {"avansqa"},
    "августка": {"avgustqa"},
    "автобуска": {"avtobusqa"},
    "авторитетка": {"avtoritetqa"},
    "автотранспортка": {"avtotransportqa"},
    "агафоновка": {"agafonovqa"},
    "агитколлективка": {"agitkollektivqa"},
    "агрегатка": {"agregatqa"},
    "активка": {"aktivqa"},
    "активлыкка": {"aktivlıqqa"},
    "александровичка": {"aleksandroviçqa"},
    "алексеевичка": {"alekseyeviçqa"},
    "анатольевичка": {"anatolʼyeviçqa", "anatolyeviçqa"},
    "бангладешка": {"bangladeşqa"},
    "банкротлыкка": {"bankrotlıqqa"},
    "бариевичка": {"barieviçqa"},
    "белгородка": {"belgorodqa"},
    "бланкка": {"blankqa"},
    "борисовичка": {"borisoviçqa"},
    "бюджетка": {"byudjetqa"},
    "варварлыкка": {"varvarlıqqa"},
    "васильевичка": {"vasilʼyeviçqa", "vasilyeviçqa"},
    "ведомостька": {"vedomostʼqa"},
    "велосипедка": {"velosipedqa"},
    "викторовичка": {"viktoroviçqa"},
    "владивостокка": {"vladivostokqa"},
    "владимировичка": {"vladimiroviçqa"},
    "властька": {"vlastʼqa"},
    "волостька": {"volostʼqa"},
    "ворошиловка": {"voroşilovqa"},
    "гарантка": {"garantqa"},
    "галлямовка": {"gallyamovqa"},
    "геннадьевичка": {"gennadʼyeviçqa", "gennadyeviçqa"},
    "госмановка": {"ğosmanovqa"},
    "гражданлыкка": {"grajdanlıqqa"},
    "грантка": {"grantqa"},
    "гротескка": {"groteskqa"},
    "грунтка": {"gruntqa"},
    "гыйльметдиновка": {"ğıylmetdinovqa"},
    "диалогка": {"dialogqa"},
    "дмитриевичка": {"dmitrieviçqa"},
    "егоровичка": {"yegoroviçqa"},
    "егоровка": {"yegorovqa"},
    "екатеринбургка": {"yekaterinburgqa"},
    "ермакка": {"yermakqa"},
    "законлылыкка": {"zakonlılıqqa"},
    "залогка": {"zalogqa"},
    "заправщикка": {"zapravşçikqa"},
    "ивановичка": {"ivanoviçqa"},
    "извозчикка": {"izvozçikqa"},
    "инвалидка": {"invalidqa"},
    "иосифовичка": {"iosifoviçqa"},
    "исааковичка": {"isaakoviçqa"},
    "кабинетка": {"kabinetqa"},
    "кандидатлыкка": {"kandidatlıqqa"},
    "квадратка": {"kvadratqa"},
    "киловаттка": {"kilovattqa"},
    "кладка": {"kladqa"},
    "класска": {"klassqa"},
    "клубка": {"klubqa"},
    "коллективка": {"kollektivqa"},
    "коллективлыкка": {"kollektivlıqqa"},
    "колчакка": {"kolçakqa"},
    "комбинатка": {"kombinatqa"},
    "комиссариатка": {"komissariatqa"},
    "комитетка": {"komitetqa"},
    "коммунистка": {"kommunistqa"},
    "комплекска": {"kompleksqa"},
    "комсомолецка": {"komsomolesqa"},
    # Reviewed back-vowel Tatar endings on borrowed stems.
    "пфальцка": {"pfalʼtsqa"},
    "полководецка": {"polkovodesqa"},
    "активист-комсомолецка": {"aktivist-komsomolesqa"},
    "америкалыларныкы": {"amerikalılarnıqı"},
    "больницасыныкы": {"bolʼnitsasınıqı"},
    "кавказныкында": {"kavkaznıqında"},
    "инициатвалыкның": {"initsiatvalıqnıñ"},
    "инициативалырак": {"initsiativalıraq"},
    "рациональрак": {"ratsionalʼraq"},
    "реакционлыкны": {"reaksionlıqnı"},
    "революционлыкның": {"revolyutsionlıqnıñ"},
    "социалист-революционерларныкы": {"sotsialist-revolyutsionerlarnıqı"},
    "станокларныкыннан": {"stanoklarnıqınnan"},
    "конвертка": {"konvertqa"},
    "конгресска": {"kongressqa"},
    "конкурентлыкка": {"konkurentlıqqa"},
    "конкурентлылыкка": {"konkurentlılıqqa"},
    "конкурска": {"konkursqa"},
    "константиновичка": {"konstantinoviçqa"},
    "контактка": {"kontaktqa"},
    "контекстка": {"kontekstqa"},
    "контрактка": {"kontraktqa"},
    "контрастка": {"kontrastqa"},
    "контрастлыкка": {"kontrastlıqqa"},
    "конфликтка": {"konfliktqa"},
    "коронавируска": {"koronavirusqa"},
    "корпуска": {"korpusqa"},
    "космоска": {"kosmosqa"},
    "кпсска": {"kpssqa"},
    "крепостька": {"krepostʼqa"},
    "кроликка": {"krolikqa"},
    "кронштадтка": {"kronştadtqa"},
    "кросска": {"krossqa"},
    "круппка": {"kruppqa"},
    "крыжовникка": {"krıjovnikqa"},
    "кулакка": {"kulakqa"},
    "курортка": {"kurortqa"},
    "кустарьчылыкка": {"kustarʼçılıqqa"},
    "лейтмотивка": {"leytmotivqa"},
    "ликвидаторлыкка": {"likvidatorlıqqa"},
    "лозунгка": {"lozungqa"},
    "люксембургка": {"lyuksemburgqa"},
    "маркска": {"marksqa"},
    "мастер-класска": {"master-klassqa"},
    "михайловичка": {"mixayloviçqa"},
    "мотивка": {"motivqa"},
    "наводчикка": {"navodçikqa"},
    "налогка": {"nalogqa"},
    "наркомзагка": {"narkomzagqa"},
    "николаевичка": {"nikolayeviçqa"},
    "нью-йоркка": {"nyu-yorkqa"},
    "нью-йоркның": {"nyu-yorknıñ"},
    "объективка": {"obyektivqa"},
    "округка": {"okrugqa"},
    "оксидка": {"oksidqa"},
    "описька": {"opisʼqa"},
    "отпускка": {"otpuskqa"},
    "павловичка": {"pavloviçqa"},
    "параграфка": {"paragrafqa"},
    "пассивлыкка": {"passivlıqqa"},
    "педагогка": {"pedagogqa"},
    "переворотка": {"perevorotqa"},
    "перекопка": {"perekopqa"},
    "петербургка": {"peterburgqa"},
    "петровичка": {"petroviçqa"},
    "петроградка": {"petrogradqa"},
    "полкка": {"polkqa"},
    "полковникка": {"polkovnikqa"},
    "приютка": {"priyutqa"},
    "прогресска": {"progressqa"},
    "прокатка": {"prokatqa"},
    "промышленностька": {"promışlennostʼqa"},
    "пропагандистка": {"propagandistqa"},
    "пунктка": {"punktqa"},
    "пуришкевичка": {"purişkeviçqa"},
    "пятаковка": {"pyatakovqa"},
    "радиокомитетка": {"radiokomitetqa"},
    "резервка": {"rezervqa"},
    "рейхстагка": {"reyxstagqa"},
    "ростовщикка": {"rostovşçikqa"},
    "рузвельтка": {"ruzvelʼtqa"},
    "санкт-петербургка": {"sankt-peterburgqa"},
    "секундка": {"sekundqa"},
    "сервиска": {"servisqa"},
    "сервитутка": {"servitutqa"},
    "сергеевичка": {"sergeyeviçqa"},
    "ситдиковка": {"sitdikovqa"},
    "скромныйлыкка": {"skromnıylıqqa"},
    "советка": {"sovetqa"},
    "сократовка": {"sokratovqa"},
    "составка": {"sostavqa"},
    "социал-демократка": {"sotsial-demokratqa"},
    "специальностька": {"spetsialʼnostʼqa"},
    "срокка": {"srokqa"},
    "станокка": {"stanokqa"},
    "сюжетка": {"syujetqa"},
    "татгосиздатка": {"tatgosizdatqa"},
    "товарищка": {"tovarişçqa"},
    "университетка": {"universitetqa"},
    "участокка": {"uçastokqa"},
    "фактка": {"faktqa"},
    "фгоска": {"fgosqa"},
    "федоровичка": {"fyodoroviçqa"},
    "халиковка": {"xalikovqa"},
    "характерсызлыкка": {"xaraktersızlıqqa"},
    "хулиганлыкка": {"xuliganlıqqa"},
    "частька": {"çastʼqa"},
    "чиновникка": {"çinovnikqa"},
    "чиновниклыкка": {"çinovniklıqqa"},
    "шляпниковка": {"şlyapnikovqa"},
    "эквивалентлыкка": {"ekvivalentlıqqa"},
    "экономистка": {"ekonomistqa"},
    "эльзаска": {"elʼzasqa"},
    "энгельска": {"engelʼsqa"},
    "юденичка": {"yudeniçqa"},
    "яковлевичка": {"yakovleviçqa"},
    # Reviewed forms with -lıq followed by the dative -qa.
    "бюрократлыкка": {"byurokratlıqqa"},
    "законсызлыкка": {"zakonsızlıqqa"},
    "камералылыкка": {"kameralılıqqa"},
    "контрреволюционлыкка": {"kontrrevolyutsionlıqqa"},
    "опекунлыкка": {"opekunlıqqa"},
    "семьялыкка": {"semʼyalıqqa"},
    # Reviewed -lıq/-lek forms that retain their loanword stems.
    "авторлыгында": {"avtorlığında"},
    "адвокатлыкта": {"advokatlıqta"},
    "акбулатовадан": {"aqbulatovadan"},
    "акгвардиячелек": {"aqgvardiäçelek"},
    "активлыгына": {"aktivlığına"},
    "активлыгыннан": {"aktivlığınnan"},
    "активлыгының": {"aktivlığınıñ"},
    "властьлылыгыннан": {"vlastʼlılığınnan"},
    "гражданлыгына": {"grajdanlığına"},
    "грамоталылыгының": {"gramotalılığınıñ"},
    "законсызлыкның": {"zakonsızlıqnıñ"},
    "кандидатлыгына": {"kandidatlığına"},
    "комиссариатлыгының": {"komissariatlığınıñ"},
    "комиссарлыгының": {"komissarlığınıñ"},
    "комплектлылыгында": {"komplektlılığında"},
    "конкретлыктан": {"konkretlıqtan"},
    "консуллыгының": {"konsullığınıñ"},
    "крестьяненең": {"krestyaneneñ"},
    "крестьянка": {"krestyanka"},
    "крестьянлыкның": {"krestyanlıqnıñ"},
    "крестьянская": {"krestyanskaya"},
    "крестьянство": {"krestyanstvo"},
    "культурасызлыктан": {"kulʼturasızlıqtan"},
    "кураторлыгында": {"kuratorlığında"},
    "ликвидаторлыкның": {"likvidatorlıqnıñ"},
    "объективлыгына": {"obyektivlığına"},
    "примитивлыктан": {"primitivlıqtan"},
    "реакционлыгына": {"reaksionlığına"},
    "редакторлыгында": {"redaktorlığında"},
    "рельефлыгының": {"relʼyeflığınıñ"},
    "семьялыгына": {"semʼyalığına"},
    "семьялыгының": {"semʼyalığınıñ"},
    "судьялыгына": {"sudʼyalığına"},
    "товарлыклылыгын": {"tovarlıqlılığın"},
    "токсиклыкның": {"toksiklıqnıñ"},
    "характерсызлыктан": {"xaraktersızlıqtan"},
    "эффективлыгына": {"effektivlığına"},
}
OCCURRENCE_SPELLING_EXCEPTIONS = {
    ("sent_000060", 22, "Семенов"): {"Semyonov"},
    ("sent_000368", 1, "Федоров"): {"Fyodorov"},
    ("sent_000966", 13, "Семенов"): {"Semyonov"},
    ("sent_000966", 17, "Федоров"): {"Fyodorov"},
    ("sent_003494", 36, "Семенов"): {"Semyonov"},
    ("sent_003921", 26, "Федоров"): {"Fyodorov"},
    ("sent_006653", 3, "Семенова"): {"Semyonova"},
    ("sent_007856", 9, "Федорова"): {"Fyodorova"},
    ("sent_009170", 13, "Семенова"): {"Semyonova"},
    ("sent_009509", 19, "Пугачев"): {"Pugaçyov"},
    ("sent_010302", 44, "Федоров"): {"Fyodorov"},
    ("sent_011383", 2, "Семенов"): {"Semyonov"},
    ("sent_014300", 11, "Семенова"): {"Semyonova"},
    ("sent_015477", 33, "Семенов"): {"Semyonov"},
    ("sent_018520", 5, "Федоров"): {"Fyodorov"},
    ("sent_019326", 5, "Федоров"): {"Fyodorov"},
    ("sent_020233", 33, "Семенов"): {"Semyonov"},
    ("sent_021779", 27, "Федоров"): {"Fyodorov"},
    ("sent_023621", 5, "Озеровның"): {"Ozyorovnıñ"},
    ("sent_002422", 4, "Киселев"): {"Kiselyov"},
    ("sent_002649", 28, "Горбачев"): {"Gorbaçyov"},
    ("sent_005196", 34, "Киселев"): {"Kiselyov"},
    ("sent_005394", 5, "Грачева"): {"Graçyova"},
    ("sent_020730", 10, "Горбачев"): {"Gorbaçyov"},
    ("sent_020922", 12, "Пономарева"): {"Ponomaryova"},
    ("sent_027351", 15, "Журавлев"): {"Juravlyov"},
    ("sent_028343", 34, "Журавлев"): {"Juravlyov"},
    ("sent_009672", 15, "Семенович"): {"Semyonoviç"},
    ("sent_013588", 14, "Семенович"): {"Semyonoviç"},
    ("sent_014672", 16, "СЕМЕНОВ"): {"SEMYONOV"},
    ("sent_001351", 26, "Ева"): {"Yeva"},
    ("sent_001351", 27, "Янева"): {"Yaneva"},
    ("sent_001351", 29, "Ежова"): {"Yejova"},
    # Reviewed personal initials formed from the first letter of the Latin spelling.
    ("sent_001319", 18, "Я.С"): {"Y.S"},
    ("sent_004716", 40, "Ю.Ф."): {"Y.F."},
    ("sent_006076", 22, "И.Е."): {"İ.Y."},
    ("sent_009188", 25, "А.Я."): {"A.Y."},
    ("sent_010280", 7, "Н.Е."): {"N.Y."},
    ("sent_014020", 31, "Я"): {"Y"},
    ("sent_014427", 4, "Е.И"): {"Y.İ"},
    ("sent_014427", 16, "Е.И"): {"Y.İ"},
    ("sent_014841", 19, "А.Е."): {"A.Y."},
    ("sent_019077", 6, "Т.Ю."): {"T.Y."},
    ("sent_024232", 23, "Е.К."): {"Y.K."},
    ("sent_025580", 1, "Е.И."): {"Y.İ."},
    ("sent_025580", 16, "Е.И."): {"Y.İ."},
    ("sent_005515", 11, "Чаяновның-Кондратьевның"): {"Çayanovnıñ-Kondratyevnıñ"},
    ("sent_005852", 20, "Жәникеев"): {"Jänikeyev"},
    ("sent_007949", 18, "НОВО-ЕГОРОВКА"): {"NOVO-YEGOROVKA"},
    ("sent_002178", 31, "Федоровканы"): {"Fyodorovkanı"},
    ("sent_006071", 34, "Елхов"): {"Yelxov"},
    ("sent_000064", 37, "Алешкино"): {"Alyoşkino"},
    ("sent_021107", 28, "Сычевка"): {"Sıçyovka"},
    ("sent_012971", 13, "Игнатовка"): {"İgnatovqa"},
    ("sent_012971", 31, "Игнатовка"): {"İgnatovqa"},
    ("sent_000236", 25, "Семенов"): {"Semyonov"},
    ("sent_027633", 0, "Н.Б.Ефимов"): {"N.B.Yefimov"},
    ("sent_000896", 25, "Бушуев"): {"Buşuyev"},
    ("sent_009815", 28, "Бушуев"): {"Buşuyev"},
    ("sent_017045", 21, "Бушуев"): {"Buşuyev"},
    ("sent_005981", 30, "Киселев"): {"Kiselyov"},
    ("sent_009538", 23, "Федоров"): {"Fyodorov"},
    ("sent_020835", 23, "Киселева"): {"Kiselyova"},
    ("sent_003109", 32, "Семенов"): {"Semyonov"},
    ("sent_001157", 19, "Журавлев"): {"Juravlyov"},
    ("sent_009577", 29, "Пономарева"): {"Ponomaryova"},
    ("sent_022361", 29, "Журавлевны"): {"Juravlyovnı"},
    ("sent_001653", 16, "Огарев"): {"Ogaryov"},
    ("sent_003020", 14, "Огарев"): {"Ogaryov"},
    ("sent_004949", 12, "Грачев-Штаниннар"): {"Graçyov-Ştaninnar"},
    ("sent_019922", 14, "Грачев"): {"Graçyov"},
    ("sent_007640", 5, "Ә.Еникинең"): {"Ä.Yenikineñ"},
    ("sent_007640", 15, "Ә.Еникинең"): {"Ä.Yenikineñ"},
    ("sent_016117", 32, "Ә.Ерикәй"): {"Ä.Yerikäy"},
    ("sent_004553", 3, "Бакаев"): {"Baqayev"},
    ("sent_009989", 25, "Бакаева"): {"Baqayeva"},
    ("sent_009086", 25, "Каюмованы"): {"Qayumovanı"},
    ("sent_018283", 37, "Бакаев"): {"Baqayev"},
    ("sent_023000", 34, "Бакаева"): {"Baqayeva"},
    # Contextual readings of surnames in Tatar passages.
    ("sent_000462", 2, "Рафиков"): {"Rafiqov"},
    ("sent_000653", 0, "Гареев"): {"Ğareyev"},
    ("sent_000653", 2, "Гареев"): {"Ğareyev"},
    ("sent_000653", 4, "Гареев"): {"Ğareyev"},
    ("sent_000653", 6, "Гареев"): {"Ğareyev"},
    ("sent_000653", 8, "Гареев"): {"Ğareyev"},
    ("sent_000276", 16, "Камаева"): {"Qamayeva"},
    ("sent_000339", 42, "Кариевның"): {"Qarievnıñ"},
    ("sent_000511", 12, "Багаутдинова"): {"Bağautdinova"},
    ("sent_000588", 3, "Багаутдинова"): {"Bağautdinova"},
    ("sent_000645", 39, "Нугайбәков"): {"Nuğaybäkov"},
    ("sent_001017", 20, "Багаутдинова"): {"Bağautdinova"},
    ("sent_001017", 25, "Исхаковлар"): {"İsxaqovlar"},
    ("sent_001580", 25, "Камалованың"): {"Qamalovanıñ"},
    ("sent_001601", 20, "Багаутдинова"): {"Bağautdinova"},
    ("sent_001614", 17, "Каюмовлар"): {"Qayumovlar"},
    ("sent_002891", 18, "Камалиеваның"): {"Qamalievanıñ"},
    ("sent_003790", 32, "Исхаковлар"): {"İsxaqovlar"},
    ("sent_004251", 10, "Нугайбәков"): {"Nuğaybäkov"},
    ("sent_004814", 16, "Каюмович"): {"Qayumoviç"},
    ("sent_005749", 18, "Исхакова-Вамба"): {"İsxaqova-Vamba"},
    ("sent_004809", 12, "Аппакованың"): {"Appaqovanıñ"},
    ("sent_006470", 14, "Камаловның"): {"Qamalovnıñ"},
    ("sent_006918", 17, "Якуповны"): {"Yaqupovnı"},
    ("sent_007387", 12, "Камалиевичның"): {"Qamalieviçnıñ"},
    ("sent_008643", 0, "Камаловның"): {"Qamalovnıñ"},
    ("sent_008855", 20, "Камалиевага"): {"Qamalievağa"},
    ("sent_010926", 3, "Якуповның"): {"Yaqupovnıñ"},
    ("sent_011504", 24, "Каюмованы"): {"Qayumovanı"},
    ("sent_013150", 23, "Каюмовлар"): {"Qayumovlar"},
    ("sent_015903", 16, "Кариевның"): {"Qarievnıñ"},
    ("sent_015903", 19, "Кариевның"): {"Qarievnıñ"},
    ("sent_017137", 33, "Камалованың"): {"Qamalovanıñ"},
    ("sent_017220", 8, "Ситдиковка"): {"Sitdiqovqa"},
    ("sent_029920", 5, "Камаловның"): {"Qamalovnıñ"},
    # OCR collapsed III into Ш in the quoted century range XIII–XX.
    ("sent_005532", 31, "ХШ"): {"XIII"},
    # Treat the initial Қ in the reviewed surname as К.
    ("sent_012498", 3, "Қанильский"): {"kanilʼskiy"},
    # Personal dative forms that share source spellings with place names.
    ("sent_005372", 28, "Терентьевка"): {"Terentyevqa"},
    ("sent_011884", 17, "Соловьевка"): {"Solovyovqa"},
    ("sent_023554", 6, "Соловьевка"): {"Solovyovka"},
    ("sent_024565", 15, "Васильевка"): {"Vasilyevqa"},
    # This signless form names the Quran in the passage.
    ("sent_004569", 32, "Көрән"): {"qörʼän"},
    # A page break splits тәэмин after the hamza.
    ("sent_004637", 46, "тәэ"): {"täʼ"},
    # The dative -ка is attached to the place name Киев in this sentence.
    ("sent_001489", 2, "Киевка"): {"kievqa"},
    # These occurrences read written е as ё in the receiver stem.
    ("sent_000982", 3, "приемникта"): {"priyomnikta"},
    ("sent_000982", 31, "приемник"): {"priyomnik"},
    ("sent_018049", 11, "приемник"): {"priyomnik"},
    ("sent_018049", 35, "приемникка"): {"priyomnikqa"},
    # In these verified names, Cyrillic тц represents one /ts/ sound.
    ("sent_000113", 15, "Кратц"): {"krats"},
    ("sent_000342", 3, "Плётцензее"): {"plyotsenzeye"},
    ("sent_000838", 28, "ПОППЕЛЬВИТЦ"): {"poppelʼvits"},
    ("sent_001621", 7, "ПУТЦИГЕР-НЕРУНГ"): {"putsiger-nerung"},
    ("sent_002395", 4, "Плетцензее"): {"plyotsenzeye"},
    ("sent_003706", 3, "Гольвитцер"): {"golʼvitser"},
    # This source variant keeps the reviewed yo reading of Plötzensee.
    ("sent_005757", 4, "Плецензее"): {"plyotsenzeye"},
    # The historical quotation joins borrowed stems with native алпавытлар.
    ("sent_000596", 9, "Полицейскийләр-алпавытлар-капиталистлар"):
        {"politseyskiylär-alpawıtlar-kapitalistlar"},
    # In these contexts ка is a Tatar dative ending on a personal name.
    ("sent_002195", 38, "Бурцевка"): {"burtsevqa"},
    ("sent_005357", 3, "Козинцевка"): {"kozintsevqa"},
    ("sent_005670", 16, "Арцимовичка"): {"artsimoviçqa"},
    ("sent_005802", 6, "Северцевка"): {"severtsevqa"},
    ("sent_007169", 11, "Коштоянцка"): {"koştoyantsqa"},
    ("sent_017972", 17, "Колокольцевка"): {"kolokolʼtsevqa"},
    ("sent_026649", 17, "Колокольцевка"): {"kolokolʼtsevqa"},
    # The village name retains its reviewed yo spelling and has a lexical -ka.
    ("sent_007048", 16, "Бирючевка"): {"biryuçyovka"},
    ("sent_008148", 5, "Бирючевка"): {"biryuçyovka"},
    ("sent_017089", 41, "Бирючевка"): {"biryuçyovka"},
    ("sent_022664", 6, "Бирючевка"): {"biryuçyovka"},
    ("sent_027612", 6, "Бирючевка"): {"biryuçyovka"},
    # The Arabic prayer has a consonantal y in بِيَدِكَ (biyadika).
    ("sent_000565", 8, "биядик"): {"biyadik"},
    # The Tatar passages use фриц as a common noun for German soldiers.
    ("sent_000624", 31, "фрицларны"): {"frislarnı"},
    ("sent_008716", 36, "фриц"): {"fris"},
    ("sent_000381", 27, "е"): {"e"},
    # The temperature scale follows the Swedish initial s in Celsius.
    ("sent_000855", 28, "Цельсий"): {"selʼsiy"},
    # The inventory uses ц as the abbreviation for sentner.
    ("sent_000871", 23, "ц"): {"s"},
    ("sent_000871", 27, "ц"): {"s"},
    ("sent_000871", 28, "ц"): {"s"},
    ("sent_000871", 39, "ц"): {"s"},
    ("sent_000871", 40, "ц"): {"s"},
    # The hertz symbol carries over the reviewed s in герц → gers.
    ("sent_001123", 11, "Гц"): {"gs"},
    ("sent_001123", 21, "Гц"): {"gs"},
    ("sent_001132", 28, "плюcлы"): {"plyuslı"},
    # Company abbreviations for гавами акционерлык җәмгыяте.
    ("sent_001575", 9, "ГАҖ"): {"ğac"},
    ("sent_001575", 23, "ГАҖ"): {"ğac"},
    ("sent_001897", 8, "ен"): {"en"},
    # The road table shortens цементобетон to ц/б.
    ("sent_001965", 33, "ц/б"): {"s/b"},
    ("sent_001965", 38, "ц/б"): {"s/b"},
    # These price labels carry over the initial s of цена in Tatar.
    ("sent_009906", 24, "Сбц"): {"sbs"},
    ("sent_021134", 0, "РЦ"): {"rs"},
    ("sent_025317", 0, "РЦ"): {"rs"},
    # This Russian-form modifier is embedded in a Tatar phrase.
    ("sent_013040", 22, "ценностных"): {"sennostnıx"},
    # Repairing the genitive ending preserves the Russian stem Moskva.
    ("sent_002310", 9, "туры-Москваның"): {"turı-Moskvanıñ"},
    # The Russian book title retains ts.
    ("sent_005164", 21, "Принципы"): {"printsipı"},
    # Russian book titles retain ts in the encyclopedia family.
    ("sent_002801", 3, "Энциклопедия"): {"entsiklopediä"},
    ("sent_002801", 8, "энциклопедический"): {"entsiklopediçeskiy"},
    ("sent_002801", 18, "энциклопедия"): {"entsiklopediä"},
    ("sent_008639", 29, "энциклопедия"): {"entsiklopediä"},
    ("sent_010466", 3, "Энциклопедия"): {"entsiklopediä"},
    ("sent_010466", 10, "энциклопедический"): {"entsiklopediçeskiy"},
    ("sent_010466", 23, "энциклопедия"): {"entsiklopediä"},
    # The quotation «15-18 центнеров с гектара» retains Russian ts.
    ("sent_002554", 14, "центнеров"): {"tsentnerov"},
    # The split реак -цияләр keeps the ц reading of реакцияләр.
    ("sent_002497", 12, "цияләр"): {"siälär"},
    # Russian engineering titles retain ts in конструкции.
    ("sent_001121", 25, "конструкции"): {"konstruktsii"},
    ("sent_001121", 29, "конструкции"): {"konstruktsii"},
    # Russian passages retain ts in these otherwise reviewed families.
    ("sent_005129", 7, "фракция"): {"fraktsiä"},
    ("sent_006745", 35, "ИНСПЕКЦИЯ"): {"inspektsiä"},
    # The Russian medical reference and railway organization retain ts.
    ("sent_003376", 34, "инфекций"): {"infektsiy"},
    ("sent_008358", 12, "дирекция"): {"direktsiä"},
    # Russian and German forms retain their reviewed ts readings.
    ("sent_000649", 17, "Концепция"): {"kontseptsiä"},
    ("sent_005914", 2, "корреспонденц"): {"korrespondents"},
    # Russian names in these passages retain ts.
    ("sent_008401", 38, "доброволец"): {"dobrovolets"},
    ("sent_013582", 5, "Комсомолец"): {"komsomolets"},
    ("sent_015837", 27, "Комсомолец"): {"komsomolets"},
    ("sent_016141", 19, "Комсомолец"): {"komsomolets"},
    ("sent_023830", 35, "комсомолец"): {"komsomolets"},
    ("sent_028989", 0, "Комсомолец"): {"komsomolets"},
    # The place and ship names keep their reviewed ts readings.
    ("sent_002465", 13, "СЛАНЕЦ"): {"slanets"},
    ("sent_002591", 13, "Принц"): {"prints"},
    # Russian names, quotations, and address text retain their reviewed ts.
    ("sent_011011", 30, "центров"): {"tsentrov"},
    # The alternation labels follow китап — китабы and ак — агы.
    ("sent_006165", 5, "п-к"): {"p-q"},
    ("sent_006165", 7, "б-г"): {"b-ğ"},
    ("sent_006932", 21, "Шићапова"): {"şihapova"},
    ("sent_010393", 23, "Мәһдиев"): {"mähdiev"},
    # The quoted Russian title keeps the internal iya spelling.
    ("sent_010667", 14, "влиянии"): {"vliyanii"},
    ("sent_015386", 4, "ГАҖ"): {"ğac"},
    ("sent_015488", 1, "ГАҖ"): {"ğac"},
    ("sent_021248", 31, "енең"): {"eneñ"},
    ("sent_024208", 13, "Коршуновка"): {"korşunovqa"},
    # Continuation of энциклопе- across a printed word break.
    ("sent_028023", 21, "дияләргә"): {"diälärgä"},
    # Preserve the printed break in хаки- мият and the reviewed ädäbiyat stem.
    ("sent_001397", 27, "мият"): {"miät"},
    ("sent_010843", 32, "әдә-бияттыр"): {"ädä-biyattır"},
    # References to the poet in Tatar prose use the reviewed Tuqay stem.
    ("sent_001343", 16, "Тукаев"): {"tuqayev"},
    ("sent_002768", 14, "Тукаев"): {"tuqayev"},
    ("sent_004378", 4, "Тукаев"): {"tuqayev"},
    ("sent_005831", 3, "Тукаев"): {"tuqayev"},
    ("sent_007962", 16, "Тукаев"): {"tuqayev"},
    ("sent_008149", 31, "Тукаевның"): {"tuqayevnıñ"},
    ("sent_008752", 19, "Тукаев"): {"tuqayev"},
    ("sent_009860", 26, "Тукаев"): {"tuqayev"},
    ("sent_009860", 37, "Тукаев"): {"tuqayev"},
    ("sent_010223", 35, "Тукаев"): {"tuqayev"},
    ("sent_011918", 11, "Тукаев"): {"tuqayev"},
    ("sent_012259", 19, "Тукаев"): {"tuqayev"},
    ("sent_013125", 27, "Тукаев"): {"tuqayev"},
    ("sent_013858", 19, "Тукаев"): {"tuqayev"},
    ("sent_024066", 14, "Тукаев"): {"tuqayev"},
    ("sent_024066", 32, "Тукаев"): {"tuqayev"},
    ("sent_028693", 10, "Тукаев"): {"tuqayev"},
}
REVIEWED_STEM_SPELLINGS = {
    "гаеп": ("ğayep", "ğayıp"),
    "гаеб": ("ğayeb", "ğayıb"),
    "кыяфәт": ("qıyäfät", "qıyafät"),
    "калып-кыяфәт": ("qalıpqıyäfät", "qalıpqıyafät"),
    "шикаят": ("şiqayät", "şiqayat"),
    "тәрәкъкыят": ("täräqqıyät", "täräqqıyat"),
    "тәрәккыят": ("täräqqıyät", "täräkqıyat"),
    "җәмгыят": ("cämğıyät", "cämğıyat"),
    "жәмгыят": ("jämğıyät", "jämğıyat"),
    "жҗәмгыят": ("jcämğıyät", "jcämğıyat"),
    "хуҗалыкҗәмгыят": ("xucalıqcämğıyät", "xucalıqcämğıyat"),
    "риваят": ("riwayät", "riwayat"),
    "җинаять": ("cinayät", "cinayat"),
    "жинаять": ("jinayät", "jinayat"),
    "җиңаять": ("ciñayät", "ciñayat"),
}
UNRESOLVED_VARIANTS = {
    "г": ("g", "ğ"),
    "к": ("k", "q"),
    "е": ("e", "ye", "yı"),
    "ю": ("yu", "yü"),
    "я": ("ya", "yä", "a", "ä"),
}
_TURKIC_LOWER = str.maketrans({"I": "ı", "İ": "i"})

Fragment = tuple[str, int]
Path = tuple[tuple[Fragment, ...], ...]
Offsets = set[tuple[int, int]]


def _spelling(value: str) -> str:
    folded = unicodedata.normalize("NFC", value).translate(_TURKIC_LOWER).lower()
    if folded.isalnum():
        return folded
    return "".join(
        char for char in folded
        if char.isalnum() or unicodedata.category(char).startswith("M")
    )


def is_approved_spelling(sample_id: str, token_index: int, source: str, target: str) -> bool:
    word_forms = WORD_SPELLING_EXCEPTIONS.get(normalize_word(source), ())
    occurrence_forms = OCCURRENCE_SPELLING_EXCEPTIONS.get((sample_id, token_index, source), ())
    if not word_forms and not occurrence_forms:
        return False
    spelling = _spelling(target)
    # Separator layout is checked separately from letter correspondence.
    return any(
        spelling == _spelling(form)
        for forms in (word_forms, occurrence_forms)
        for form in forms
    )


def _match_path(path: Path, target: str, offsets: Offsets, budget: int) -> Offsets:
    for alternatives in path:
        offsets = {
            (offset + len(fragment), used + cost)
            for offset, used in offsets
            for fragment, cost in alternatives
            if used + cost <= budget and target.startswith(fragment, offset)
        }
        if not offsets:
            break
    return offsets


def _canonical_path(dsl: str, policy: Mapping[str, str]) -> Path:
    if not dsl:
        return ()
    if "{{" not in dsl:
        return (((_spelling(dsl), 0),),)
    pieces = []
    for segment in parse_dsl(dsl).segments:
        if not isinstance(segment, Choice):
            options = (segment.text,)
        elif segment.rule_id == "YA":
            options = tuple(text for _, text in segment.options)
        else:
            option = policy.get(segment.rule_id, RULES[segment.rule_id].default_option)
            options = (dict(segment.options)[option],)
        pieces.append(tuple((_spelling(text), 0) for text in options))
    return tuple(pieces)


def _has_embedded_literal(word: str) -> bool:
    return bool(_spelling(CYRILLIC_RE.sub("", word).replace(ZAMANALIF_APOSTROPHE, "")))


def _mechanical_path(
    word: str, label: str, *, reviewed_soft_sign: bool = False, reviewed_single_ts: bool = False,
) -> Path:
    pieces = []
    index = 0
    compact_vowels = dict(stem_iya_slots(word)) if "ия" in word else {}
    while index < len(word):
        char = word[index]
        surname = _surname_sequence_conversion(word, index)
        if surname is not None:
            fragment, consumed = surname
        elif label == "N" and char in "гк" and word[index + 1 : index + 2] == "ъ":
            fragment, consumed = ("ğ" if char == "г" else "q"), 2
        else:
            fragment = _char_conversion(char, word, index, label) if CYRILLIC_RE.fullmatch(char) else char
            consumed = 1
        options = [(fragment, 0)]
        if CYRILLIC_RE.fullmatch(fragment):
            options = [(form, 0) for form in UNRESOLVED_VARIANTS.get(char, ())]
        elif char == "я" and fragment in {"ya", "yä"}:
            options.append((fragment[1:], 0))
            compact_vowel = compact_vowels.get(index)
            if compact_vowel and compact_vowel != fragment[1:]:
                options.append((compact_vowel, 0))
        elif surname is not None and word.startswith("ие", index):
            options.append(("iy" + fragment[1:], 0))
        elif char == "е" and index and word[index - 1] == "и":
            options.append(("ye", 0))
        elif char == "е" and fragment == "ye":
            options.append(("e", 1))
        elif char == "ь" and reviewed_soft_sign and word[index + 1 : index + 2] in {"е", "ё", "и", "я", "ю", "о"}:
            glide = "y" if word[index + 1] in {"и", "о"} else ""
            options.append((glide, 0))
        elif (
            reviewed_single_ts and char == "т" and word[index + 1 : index + 2] == "ц"
            and _char_conversion("ц", word, index + 1, label) == "ts"
        ):
            # The next letter supplies the complete affricate in a reviewed name.
            options.append(("", 0))
        pieces.append(tuple((_spelling(form), cost) for form, cost in options))
        index += consumed
    return tuple(pieces)


def _component_paths(word: str, label: str, policy: Mapping[str, str]) -> tuple[Path, ...]:
    mechanical = _mechanical_path(word, label)
    if _has_embedded_literal(word):
        return (mechanical,)
    dsl = conversion_branches(word).suggestion(label)
    canonical = _canonical_path(dsl, policy)
    if not canonical:
        return (mechanical,)
    baseline = "".join(alternatives[0][0] for alternatives in mechanical if alternatives)
    if ("{{" in dsl and any(rule != "YA" for rule in parse_dsl(dsl).rule_ids)) or (
        _spelling(convert_for_annotation(word, label)) not in {baseline, compact_stem_iya(word, baseline)}
    ):
        # A lexical rewrite or policy controls this component's spelling.
        return (canonical,)
    return canonical, mechanical


def spelling_matches(
    source: str, target: str, policy: Mapping[str, str], *,
    legacy_e_glides: int = 0, reviewed_initial: bool = False,
    reviewed_russian_final: bool = False, reviewed_soft_sign: bool = False,
) -> bool:
    """Match the rendered spelling to a complete native or loanword conversion."""
    word = normalize_word(source.translate(_TURKIC_LOWER))
    spelling = _spelling(target)
    if not word or word in CYRILLIC_LETTER_REFERENCES:
        return _spelling(source) == spelling

    matches = list(CYRILLIC_RE.finditer(source))
    first, last = matches[0], matches[-1]
    prefix, suffix = _spelling(source[:first.start()]), _spelling(source[last.end():])
    if len(spelling) < len(prefix) + len(suffix) or not spelling.startswith(prefix) or not spelling.endswith(suffix):
        return False
    core = spelling[len(prefix):len(spelling) - len(suffix)]
    if reviewed_russian_final and word.endswith("ия") and core.endswith("iya"):
        # The context review supplies the ending. Check the rest against the regular spelling.
        core = core[:-3] + "iä"

    branches = conversion_branches(word)
    embedded_literal = _has_embedded_literal(word)
    reviewed_single_ts = reviewed_russian_final and source.istitle() and "тц" in word
    for label in ("N", "RL"):
        if not embedded_literal:
            canonical = _canonical_path(branches.suggestion(label), policy)
            if len(canonical) == 1 and (core, 0) in canonical[0]:
                return True
            if canonical and any(offset == len(core) for offset, _ in _match_path(canonical, core, {(0, 0)}, 0)):
                return True
        if reviewed_initial and len(word) == len(core) == 1:
            forms = _mechanical_path(word, label)[0]
            if any(form.startswith(core) for form, _ in forms):
                return True
        offsets: Offsets = {(0, 0)}
        for component in word.split("-"):
            part_label = _guess_hyphen_part_label(component, label)
            paths = _component_paths(component, part_label, policy)
            if (reviewed_soft_sign and "ь" in component) or (reviewed_single_ts and "тц" in component):
                # Check reviewed name spellings while preserving the other letters.
                paths += (_mechanical_path(
                    component, part_label, reviewed_soft_sign=reviewed_soft_sign,
                    reviewed_single_ts=reviewed_single_ts,
                ),)
            offsets = set().union(*(
                _match_path(path, core, offsets, legacy_e_glides)
                for path in paths
            ))
            if not offsets:
                break
        if any(offset == len(core) for offset, _ in offsets):
            return True
    if reviewed_russian_final and (word[-2:], core[-3:]) in {("ое", "oye"), ("ые", "ıye")}:
        reference_target = prefix + core[:-1] + "ı" + suffix
        if spelling_matches(
            source, reference_target, policy,
            legacy_e_glides=legacy_e_glides, reviewed_initial=reviewed_initial,
        ):
            return True
    # Compare the complete word against the regular paths after substituting
    # the reference spelling for a reviewed source stem.
    for root, (reviewed, reference) in REVIEWED_STEM_SPELLINGS.items():
        if word.startswith(root) and core.startswith(reviewed):
            reference_target = prefix + reference + core[len(reviewed):] + suffix
            return spelling_matches(
                source, reference_target, policy,
                legacy_e_glides=legacy_e_glides, reviewed_initial=reviewed_initial,
            )
    return False

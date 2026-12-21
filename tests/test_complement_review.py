import unittest
from inference.complement_review import propose, REPAIRS


def draft(slot, source, model, expected=None, evidence=None):
    token = dict(surface=source, expected=expected, model=model)
    return propose(slot, token, evidence or {})[0]


class ComplementReviewTests(unittest.TestCase):
    def test_geometry_and_vowel_labels(self):
        self.assertEqual(draft(19, "РА", "RA"), "PA")
        self.assertEqual(draft(417, "Р", "R"), "P")
        self.assertEqual(draft(2334, "е", "ye"), "e")
        self.assertEqual(draft(3333, "е", "yı"), "ye")
        self.assertEqual(draft(3333, "ю", "yü"), "yu")

    def test_dative_vs_place(self):
        self.assertEqual(draft(1558, "Хафизовка", "Xafizovqa"), "Xafizovka")
        self.assertEqual(draft(4281, "Хафизовка", "Xafizovka"), "Xafizovqa")
        self.assertEqual(draft(89, "Соловьевка", "Solovyovqa"), "Solovyovka")

    def test_context_overrides_model_and_default(self):
        self.assertEqual(draft(1081, "КФУ", "QFU", "QFU"), "KFU")
        self.assertEqual(draft(4807, "КФУ", "KFU"), "QFU")
        self.assertEqual(draft(135, "Рак", "Raq"), "Rak")
        self.assertEqual(draft(1155, "рак", "raq"), "raq")
        self.assertEqual(draft(599, "Октябрьдә", "Oktyabrʼdä"), "Oktäbrdä")
        self.assertEqual(draft(5325, "Октябрьдә", "Oktäbrdä"), "Oktyabrʼdä")

    def test_no_majority_override(self):
        self.assertEqual(
            draft(777, "кола", "qola", "kola", {"qola": 1, "kola": 40}), "qola"
        )
        self.assertEqual(
            draft(777, "ладога", "ladoğa", "ladoga", {"ladoga": 5}), "ladoga"
        )
        self.assertEqual(draft(777, "сөалем", "söalem"), "söʼalem")

    def test_repair_keeps_natural_repetition(self):
        self.assertEqual(REPAIRS[801].count("kimettelärme"), 2)
        self.assertEqual(REPAIRS[4699].count("Qazan şähäre"), 2)
        self.assertEqual(REPAIRS[4699].count("elektron poçta"), 1)
        self.assertTrue(REPAIRS[4699].endswith("cibärelä."))

    def test_yo_meaning_and_ambiguous_names(self):
        self.assertEqual(draft(477, "Королев", "Korolev"), "Korolyov")
        self.assertEqual(draft(390, "Королева", "Korolyova"), "Koroleva")
        self.assertEqual(draft(3178, "Королев", "Korolev"), "Korolyov")
        self.assertEqual(draft(429, "маркерлар", "markerlar"), "markyorlar")
        self.assertEqual(draft(685, "маркерлар", "markyorlar"), "markerlar")
        self.assertEqual(draft(471, "все", "vse"), "vsyo")
        self.assertEqual(draft(777, "все", "vse"), "vse")
        self.assertEqual(draft(2582, "Поселение", "Posyolenie"), "Poselenie")

    def test_russian_glosses_and_mixed_tatar_phrases(self):
        self.assertEqual(draft(30, "наклонение", "naklonenie"), "nakloneniye")
        self.assertEqual(draft(1262, "наклонение", "nakloneniye"), "naklonenie")
        self.assertEqual(draft(873, "ое", "oyı"), "oye")
        self.assertEqual(draft(195, "Освобождение", "Osvobojdeniye"), "Osvobojdenie")
        self.assertEqual(draft(1291, "Поселение", "Poseleniye"), "Poselenie")
        self.assertEqual(draft(1336, "доброволец", "dobrovoles"), "dobrovolets")
        self.assertEqual(draft(503, "доброволец", "dobrovoles"), "dobrovoles")
        self.assertEqual(draft(4958, "собрания", "sobraniya"), "sobraniä")

    def test_g19p_is_scoped_to_approved_occurrences(self):
        for slots, source, model, approved in [
            ([421], "Нефедов", "Nefedov", "Nefyodov"),
            ([512, 2021, 4243], "Чернышев", "Çernışev", "Çernışov"),
            ([405, 1665], "Фомичев", "Fomiçev", "Fomiçov"),
            ([3108], "Грачев", "Graçev", "Graçov"),
            ([678], "Сухарев", "Suxarev", "Suxaryov"),
            ([5402], "Токарев", "Tokaryov", "Tokarev"),
            ([3489], "Ведерников", "Vedyornikov", "Vedernikov"),
        ]:
            for slot in slots:
                self.assertEqual(draft(slot, source, model), approved)
            self.assertEqual(draft(777, source, model), model)

    def test_yo_approved_stems_and_suffixes(self):
        self.assertEqual(draft(1294, "Чернышевка", "Çernışevqa"), "Çernışovka")
        self.assertEqual(draft(1943, "Аленаны", "Alenanı"), "Alyonanı")
        self.assertEqual(draft(795, "Флераның", "Fleranıñ"), "Flyoranıñ")

    def test_manevr_restores_yo_only_in_the_story_title(self):
        self.assertEqual(draft(42, "маневрын", "manevrın"), "manevrın")
        self.assertEqual(draft(2549, "маневрда", "manyovrda"), "manevrda")
        self.assertEqual(draft(5669, "Маневрда", "Manyovrda"), "Manevrda")
        for slot in (302, 2008, 2764, 5959):
            self.assertEqual(draft(slot, "маневрда", "manevrda"), "manyovrda")

    def test_omitted_yo_in_names_commands_and_compounds(self):
        for slot in (588, 2322, 3591):
            self.assertEqual(draft(slot, "Петрдан", "Petrdan"), "Pyotrdan")
        self.assertEqual(draft(714, "Петрда", "Petrda"), "Pyotrda")
        self.assertEqual(draft(1381, "Петрнын", "Petrnın"), "Pyotrnın")
        self.assertEqual(draft(2276, "Петрлар", "Petrlar"), "Pyotrlar")
        self.assertEqual(draft(635, "Петраны", "Petranı"), "Petranı")
        self.assertEqual(draft(4350, "подъем", "podyem"), "podyom")
        self.assertEqual(draft(4845, "пошел", "poşel"), "poşol")
        self.assertEqual(draft(5977, "инженер-сапер", "injener-saper"), "injener-sapyor")

    def test_calendar_month_and_revolution(self):
        self.assertEqual(draft(220, "Октябрьдагы", "Oktyabrʼdağı"), "Oktäbrdağı")
        self.assertEqual(draft(4359, "Октябрьнең", "Oktyabrʼneñ"), "Oktäbrneñ")
        self.assertEqual(draft(4471, "Октябрьгә", "Oktäbrgä"), "Oktyabrʼgä")

    def test_kurgan_depends_on_meaning(self):
        self.assertEqual(draft(194, "курганны", "qurğannı"), "kurgannı")
        self.assertEqual(draft(490, "курганнары", "qurğannarı"), "kurgannarı")
        self.assertEqual(draft(2971, "курганнар", "qurğannar"), "kurgannar")
        for slot in (524, 2463, 4451):
            self.assertEqual(draft(slot, "Курганда", "Kurganda"), "Qurğanda")
        self.assertEqual(draft(994, "Курганнан", "Kurgannan"), "Qurğannan")
        self.assertEqual(draft(2274, "Курганнан", "Qurğannan"), "Kurgannan")
        self.assertEqual(draft(824, "Курганга", "Qurğanğa"), "Kurganğa")
        self.assertEqual(
            draft(107, "курганга", "qurğanğa", "kurganğa", {"kurganğa": 2}), "qurğanğa"
        )
        self.assertEqual(draft(2137, "Курганны", "Qurğannı"), "Kurgannı")
        self.assertEqual(draft(1618, "курганнары", "qurğannarı"), "kurgannarı")
        self.assertEqual(draft(122, "курганнары", "kurgannarı"), "qurğannarı")
        self.assertEqual(draft(369, "курганы", "kurganı"), "qurğanı")
        self.assertEqual(draft(906, "Курганны", "Qurğannı"), "Kurgannı")
        self.assertEqual(draft(5574, "Курган", "Kurgan"), "Qurğan")

    def test_yermak_and_channel_depend_on_context_even_at_sentence_start(self):
        for slot in (249, 703, 2509):
            self.assertEqual(draft(slot, "Ермакның", "Yırmaqnıñ"), "Yermaknıñ")
        self.assertEqual(draft(4467, "Ермакның", "Yermaknıñ"), "Yırmaqnıñ")
        for slot in (1396, 2125, 5330):
            self.assertEqual(draft(slot, "ермакның", "yermaknıñ"), "yırmaqnıñ")

    def test_personal_names_depend_on_the_referent(self):
        for slot in (75, 1677, 1714):
            self.assertEqual(draft(slot, "Ярмөхәммәт", "Yärmöxämmät"), "Yarmöxämmät")
        self.assertEqual(draft(134, "Кариб", "Karib"), "Qarib")
        self.assertEqual(draft(148, "Давыдов", "Dawıdov"), "Davıdov")
        self.assertEqual(draft(770, "Мәдияр", "Mädiyär"), "Mädiar")
        self.assertEqual(draft(1645, "Камилла", "Qamilla"), "Kamilla")
        self.assertEqual(draft(5147, "Алялетдин", "Alyaletdin"), "Aläletdin")
        self.assertEqual(draft(41, "Альфред", "Alfred"), "Alʼfred")
        for slot in (815, 1525, 1668, 3107, 4684):
            self.assertEqual(draft(slot, "Альфред", "Alʼfred"), "Alfred")
        for slot in (1315, 4015):
            self.assertEqual(draft(slot, "Марсель", "Marselʼ"), "Marsel")
        for slot in (301, 622, 3780):
            self.assertEqual(draft(slot, "Марсельнең", "Marselʼneñ"), "Marselneñ")
        self.assertEqual(draft(411, "Яхин", "Yaxin"), "Yäxin")
        self.assertEqual(draft(531, "Давыдовка", "Davıdovqa"), "Dawıdovqa")
        self.assertEqual(draft(966, "Якуб", "Yaqub"), "Yakub")
        self.assertEqual(draft(5185, "Якуб", "Yaqub"), "Yaqub")
        self.assertEqual(draft(4568, "Гомер", "Ğomer"), "Gomer")
        self.assertEqual(draft(1642, "гомер", "ğomer"), "ğomer")

    def test_common_nouns_and_place_names(self):
        self.assertEqual(draft(1830, "акты", "aktı"), "aqtı")
        self.assertEqual(draft(3795, "Комсомолец", "Komsomoles"), "Komsomolets")
        self.assertEqual(draft(5764, "Яния", "Yäniä"), "Yaniä")
        self.assertEqual(draft(409, "фриц", "frits"), "fris")
        self.assertEqual(draft(3273, "Фриц", "Frits"), "Fris")
        for slot in (4478, 5196):
            self.assertEqual(draft(slot, "Фриц", "Frits"), "Fris")
        self.assertEqual(draft(2724, "Конвенция", "Konvensiä"), "Konventsiya")
        self.assertEqual(draft(4849, "Виктория", "Viktoriä"), "Viktoriya")
        self.assertEqual(draft(4782, "виктория", "viktoriä"), "viktoriä")
        self.assertEqual(draft(2382, "Фриц", "Frits"), "Frits")
        self.assertEqual(draft(2896, "дворецны", "dvoretsnı"), "dvoresnı")
        self.assertEqual(draft(3859, "ОЛАУ", "OLAW"), "OLAU")
        self.assertEqual(draft(3813, "олау", "olaw"), "olaw")
        self.assertEqual(draft(5549, "Эйлау", "Eylaw"), "Eylau")
        self.assertEqual(draft(6008, "Отарка", "Otarqa"), "Otarka")

    def test_final_consonants_glides_and_suffix_overlap(self):
        self.assertEqual(draft(1267, "Төнбоек", "Tönboyık"), "Tönboyıq")
        self.assertEqual(draft(1584, "Ихтиляль", "İxtilyäl"), "İxtiläl")
        self.assertEqual(draft(1753, "Әл-Хәлик", "Äl-Xälik"), "Äl-Xäliq")
        self.assertEqual(draft(2444, "ямщик", "yämşçik"), "yamşçik")
        self.assertEqual(draft(5328, "асфальтта", "asfalʼtta"), "asfalʼta")

    def test_symbols_units_and_initials(self):
        self.assertEqual(draft(2702, "у", "u"), "y")
        self.assertEqual(draft(3195, "ху", "xu"), "xy")
        self.assertEqual(draft(5780, "у", "u"), "u")
        for slot in (4357, 5208, 5813):
            self.assertEqual(draft(slot, "га", "ğa"), "ga")
        self.assertEqual(draft(6105, "га", "ğa"), "ğa")
        self.assertEqual(draft(6060, "ЯС", "YAS"), "YS")

    def test_hamza_and_ayn_in_context(self):
        self.assertEqual(draft(445, "һәйәтенең", "häyäteneñ"), "häyʼäteneñ")
        self.assertEqual(draft(1503, "ләихә", "läixä"), "läʼixä")
        self.assertEqual(draft(1503, "ләихәгә", "läixägä"), "läʼixägä")
        self.assertEqual(draft(4062, "Мөтәәссир", "Mötäässir"), "Mötäʼässir")
        self.assertEqual(draft(4912, "жаиз", "jaiz"), "jaʼiz")
        self.assertEqual(draft(5294, "Бәраә", "Bäraä"), "Bäraʼä")
        self.assertEqual(draft(5803, "тәгәлә", "tägälä"), "täğälä")
        self.assertEqual(draft(5803, "хатаән", "xataän"), "xataʼän")
        self.assertEqual(draft(2297, "нәсгәә", "näsgää"), "näsğää")
        self.assertEqual(draft(2297, "гәзәәбәк", "gäzääbäk"), "ğäzääbäk")
        self.assertEqual(draft(2321, "Рәгаиб", "Räğaib"), "Räğaʼib")
        self.assertEqual(draft(2511, "Загел", "Zagel"), "Zağel")
        self.assertEqual(draft(2822, "гәбдүһү", "gäbdühü"), "ğäbdühü")
        self.assertEqual(draft(3221, "Мәдаин", "Mädain"), "Mädaʼin")
        self.assertEqual(draft(5803, "гәмдән", "gämdän"), "ğämdän")
        self.assertEqual(draft(5803, "гәлә", "gälä"), "ğälä")
        self.assertEqual(draft(5803, "нияһ", "niäh"), "niyäh")

    def test_village_and_retained_personal_names(self):
        self.assertEqual(draft(748, "Янгелденең", "Yängeldeneñ"), "Yangeldeneñ")
        self.assertEqual(draft(1279, "Бәһаэддин", "Bähaeddin"), "Bähaeddin")
        self.assertEqual(draft(2176, "Нәүмәтова", "Näümätova"), "Näümätova")

    def test_calendar_and_other_homonyms(self):
        self.assertEqual(draft(271, "октябрьлылар", "oktäbrlılar"), "oktyabrʼlılar")
        self.assertEqual(draft(2029, "Октябрьдагы", "Oktyabrʼdağı"), "Oktäbrdağı")
        self.assertEqual(draft(3343, "Октябрьда", "Oktyabrʼda"), "Oktäbrda")
        self.assertEqual(draft(1530, "куба", "kuba"), "quba")
        self.assertEqual(draft(2622, "казаклар", "kazaklar"), "qazaqlar")
        self.assertEqual(draft(2622, "Казак", "Kazak"), "Qazaq")
        self.assertEqual(draft(2923, "диваны", "diwanı"), "divanı")

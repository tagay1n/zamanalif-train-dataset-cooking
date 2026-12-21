import unittest
from inference.complement_review import propose, REPAIRS


def draft(slot, source, model, expected=None, evidence=None):
    token = dict(surface=source, expected=expected, model=model)
    return propose(slot, token, evidence or {})[0]


class ComplementReviewTests(unittest.TestCase):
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
        self.assertEqual(draft(2582, "Поселение", "Posyolenie"), "Poseleniye")

    def test_g19p_is_scoped_to_approved_occurrences(self):
        for slots, source, model, approved in [
            ([421], "Нефедов", "Nefedov", "Nefyodov"),
            ([512, 2021, 4243], "Чернышев", "Çernışev", "Çernışov"),
            ([405, 1665], "Фомичев", "Fomiçev", "Fomiçov"),
            ([3108], "Грачев", "Graçev", "Graçov"),
            ([678], "Сухарев", "Suxarev", "Suxaryov"),
            ([5402], "Токарев", "Tokarev", "Tokaryov"),
        ]:
            for slot in slots:
                self.assertEqual(draft(slot, source, model), approved)
            self.assertEqual(draft(777, source, model), model)

    def test_yo_approved_stems_and_suffixes(self):
        self.assertEqual(draft(1294, "Чернышевка", "Çernışevqa"), "Çernışovka")
        self.assertEqual(draft(1943, "Аленаны", "Alenanı"), "Alyonanı")
        self.assertEqual(draft(795, "Флераның", "Fleranıñ"), "Flyoranıñ")
        self.assertEqual(draft(42, "маневрын", "manevrın"), "manyovrın")

    def test_kurgan_depends_on_meaning(self):
        self.assertEqual(draft(824, "Курганга", "Qurğanğa"), "Kurganğa")
        self.assertEqual(
            draft(107, "курганга", "qurğanğa", "kurganğa", {"kurganğa": 2}), "qurğanğa"
        )
        self.assertEqual(draft(2137, "Курганны", "Kurgannı"), "Qurğannı")
        self.assertEqual(draft(369, "курганы", "kurganı"), "qurğanı")
        self.assertEqual(draft(906, "Курганны", "Qurğannı"), "Kurgannı")
        self.assertEqual(draft(5574, "Курган", "Kurgan"), "Qurğan")

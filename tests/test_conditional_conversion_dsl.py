from __future__ import annotations

import unittest

from tatar_preannotator.conversion import DslError, parse_dsl, resolve_dsl
from tatar_preannotator.word_export import (
    annotation_suggestion,
    classify_project,
    conversion_branches,
    convert_for_annotation,
    convert_for_annotation_dsl,
)


class ConditionalConversionDslTests(unittest.TestCase):
    def assert_origin_independent(self, word: str, expected: str) -> None:
        branches = conversion_branches(word)

        self.assertEqual(branches.state, "origin_independent")
        self.assertEqual(branches.native_dsl, expected)
        self.assertEqual(branches.loanword_dsl, expected)

    def assert_origin_dependent(self, word: str, native: str, loanword: str) -> None:
        branches = conversion_branches(word)

        self.assertEqual(branches.state, "origin_dependent")
        self.assertEqual(branches.native_dsl, native)
        self.assertEqual(branches.loanword_dsl, loanword)

    def test_stem_final_iya_is_compact(self) -> None:
        cases = (
            ("орфография", "RL", "orfografiä"),
            ("Россия", "RL", "Rossiä"),
            ("англияга", "RL", "angliäğa"),
            ("партия-организациясе", "RL", "partiä-organizatsiäse"),
            ("Таня", "RL", "Tanya"),
            ("әдәбият", "N", "ädäbiyat"),
            ("кия", "N", "kiä"),
            ("бияләй", "N", "biäläy"),
            ("бияләй-пирчәткәләре", "N", "biäläy-pirçätkäläre"),
        )
        for source, label, expected in cases:
            with self.subTest(source=source):
                self.assertEqual(convert_for_annotation_dsl(source, label), expected)

    def test_origin_branch_difference_is_not_inline_dsl(self) -> None:
        branches = conversion_branches("авыл")

        self.assertEqual(branches.state, "origin_dependent")
        self.assertEqual(branches.native_dsl, "awıl")
        self.assertEqual(branches.loanword_dsl, "avıl")
        self.assertNotIn("{{", branches.native_dsl)
        self.assertNotIn("{{", branches.loanword_dsl)

    def test_general_conditional_rules_still_produce_plain_suggestions(self) -> None:
        cases = [
            ("вакыт", "N", "waqıt"),
            ("проект", "RL", "proekt"),
            ("позиция", "RL", "pozitsiä"),
            ("яңа", "N", "yaña"),
            ("ел", "N", "yıl"),
            ("юл", "N", "yul"),
            ("юкә", "N", "yükä"),
            ("тию", "N", "tiyü"),
            ("пицца", "RL", "pitsa"),
            ("меццо", "RL", "metso"),
        ]

        for word, label, expected in cases:
            with self.subTest(word=word, label=label):
                self.assertEqual(convert_for_annotation(word, label), expected)

    def test_c_uses_plain_spellings_without_inline_dsl(self) -> None:
        for word, expected in [
            ("ретроспекция", "retrospektsiä"),
            ("немецләрне", "nemeslärne"),
            ("принцип", "prinsip"),
            ("пицца", "pitsa"),
        ]:
            with self.subTest(word=word):
                suggestion = convert_for_annotation_dsl(word, "RL")
                self.assertEqual(suggestion, expected)
                self.assertNotIn("{{", suggestion)

    def test_final_ts_suffix_policy_does_not_cover_internal_root_ts(self) -> None:
        self.assertEqual(convert_for_annotation_dsl("лицей", "RL"), "litsey")

    def test_loanword_ou_is_not_general_policy_dsl(self) -> None:
        self.assertEqual(convert_for_annotation_dsl("соус", "RL"), "sous")
        self.assertEqual(convert_for_annotation_dsl("боулинг", "RL"), "bowling")

    def test_loanword_stems_use_tatar_g_k_suffix_conversion(self) -> None:
        cases = [
            ("законга", "zakonğa"),
            ("принципларга", "prinsiplarğa"),
            ("аббревиатурадагы", "abbreviaturadağı"),
            ("архивка", "arxivqa"),
            ("алфавитка", "alfavitqa"),
            ("авторлык", "avtorlıq"),
            ("адвокатлык", "advokatlıq"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "RL"), expected)

    def test_loanword_stem_g_k_still_uses_plain_letters(self) -> None:
        for word, expected in [
            ("банк", "bank"),
            ("газет", "gazet"),
            ("график", "grafik"),
            ("интрига", "intriga"),
            ("кодекс", "kodeks"),
        ]:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "RL"), expected)

    def test_deterministic_words_are_origin_independent(self) -> None:
        for word, expected in [
            ("казыят", "qazıyät"),
            ("казыятләр", "qazıyätlär"),
            ("ияк", "iäk"),
            ("шәһәр", "şähär"),
            ("әни", "äni"),
            ("зәңгәр", "zäñgär"),
            ("бала", "bala"),
        ]:
            with self.subTest(word=word):
                self.assert_origin_independent(word, expected)

    def test_origin_dependent_words_go_to_dictionary_review(self) -> None:
        cases = [
            ("авыл", "awıl", "avıl"),
            ("актив", "aqtiw", "aktiv"),
            ("вакыт", "waqıt", "vakıt"),
            ("поезд", "poyızd", "poyezd"),
        ]

        for word, native, loanword in cases:
            with self.subTest(word=word):
                self.assert_origin_dependent(word, native, loanword)

    def test_deterministic_lexical_cases_are_not_encoded_as_policy_dsl(self) -> None:
        for word, label in [
            ("мәгънә", "N"),
            ("җәмәгать", "N"),
        ]:
            with self.subTest(word=word, label=label):
                dsl = convert_for_annotation_dsl(word, label)
                self.assertNotIn("{{", dsl)

    def test_origin_dependent_lexical_cases_remain_review_items(self) -> None:
        for word in [
            "мәгънә",
            "җәмәгать",
            "башка",
        ]:
            with self.subTest(word=word):
                self.assertNotEqual(conversion_branches(word).state, "origin_independent")

    def test_month_names_use_ordinary_conversion_and_other_rules(self) -> None:
        cases = [
            ("гыйнвар", "N", "ğinwar", "ğinwar"),
            ("гыйнварына", "N", "ğinwarına", "ğinwarına"),
            ("июнь", "RL", "iyunʼ", "iyunʼ"),
            ("июль", "RL", "iyulʼ", "iyulʼ"),
            ("сентябрендә", "RL", "sentyabrendä", "sentyabrendä"),
            ("октябрь", "RL", "oktyabrʼ", "oktyabrʼ"),
            ("ноябрь", "N", "noyabr", "noyabr"),
            ("декабрь", "RL", "dekabrʼ", "dekabrʼ"),
        ]

        for word, label, expected_dsl, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, label)
                self.assertEqual(dsl, expected_dsl)
                self.assertEqual(resolve_dsl(dsl), expected)

        self.assertEqual(classify_project("гыйнварга", "N")["key"], "catchall")
        self.assertEqual(classify_project("июнь", "RL")["key"], "catchall")
        self.assertEqual(
            classify_project("октябрена", "RL")["key"],
            "catchall",
        )

    def test_figyl_stem_preserves_written_vowels(self) -> None:
        cases = [
            ("фигыль", "fiğıl"),
            ("фигыльләрдә", "fiğıllärdä"),
            ("фигыле", "fiğıle"),
            ("фигылъ", "fiğıl"),
            ("билфигыль", "bilfiğıl"),
            ("шөгыль-фигыль", "şöğıl-fiğıl"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(conversion_branches(word).state, "origin_independent")
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

        legacy = "{{FIGYL_STEM|antat=fiğıl|pdf=fiğel}}lärdä"
        self.assertEqual(resolve_dsl(legacy), "fiğellärdä")
        self.assertEqual(resolve_dsl(legacy, {"FIGYL_STEM": "antat"}), "fiğıllärdä")

    def test_shigyr_stem_preserves_written_vowels(self) -> None:
        cases = [
            ("шигырь", "şiğır"),
            ("шигыре", "şiğıre"),
            ("шигырънең", "şiğırneñ"),
            ("шигырҗләренең", "şiğırcläreneñ"),
            ("шигырь-шигри", "şiğır-şiğri"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)
        self.assertEqual(conversion_branches("шигырь").state, "origin_independent")

        legacy = "{{SHIGYR_STEM|antat=şiğır|pdf=şiğer}}lärdä"
        self.assertEqual(resolve_dsl(legacy), "şiğerlärdä")
        self.assertEqual(resolve_dsl(legacy, {"SHIGYR_STEM": "antat"}), "şiğırlärdä")

    def test_paper_stem_preserves_written_vowels(self) -> None:
        cases = (
            ("кәгазь", "qäğaz"),
            ("кәгазъдә", "qäğazdä"),
            ("кагазләрен", "qağazlären"),
            ("кагәздә", "qağäzdä"),
            ("кәгазь-каләм", "qäğaz-qaläm"),
        )
        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(conversion_branches(word).state, "origin_independent")
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

        legacy = "{{KAGAZ_STEM|antat=käğaz|pdf=qäğäz}}dä"
        self.assertEqual(resolve_dsl(legacy), "qäğäzdä")
        self.assertEqual(resolve_dsl(legacy, {"KAGAZ_STEM": "antat"}), "käğazdä")

    def test_mashgul_stem_preserves_written_vowels(self) -> None:
        cases = (
            ("мәшгуль", "mäşğul"),
            ("мәшгүл", "mäşğül"),
            ("мәшгульлек", "mäşğullek"),
            ("үзмәшгуль", "üzmäşğul"),
            ("үзмәшгулмәшгульләр", "üzmäşğulmäşğullär"),
        )
        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(conversion_branches(word).state, "origin_independent")
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

        legacy = "{{MASHGUL_STEM|antat=mäşğul|pdf=mäşğül}}lek"
        self.assertEqual(resolve_dsl(legacy), "mäşğüllek")
        self.assertEqual(resolve_dsl(legacy, {"MASHGUL_STEM": "antat"}), "mäşğullek")

    def test_ijtimagiy_keeps_ıy_while_erzya_retains_ya_policy(self) -> None:
        for word, expected in (
            ("иҗтимагый", "ictimağıy"),
            ("иҗтимагый-сәяси", "ictimağıy-säyäsi"),
        ):
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "N")
                self.assertEqual(dsl, expected)
                self.assertEqual(resolve_dsl(dsl, {"IJTIMAGIY_STEM": "pdf"}), expected)

        erzya = convert_for_annotation_dsl("мордва-ерзя", "RL")
        self.assertEqual(erzya, "mordva-erz{{YA|ya=ya|ya_front=yä|a=a|ae=ä}}")
        self.assertEqual(resolve_dsl(erzya), "mordva-erzya")
        self.assertEqual(resolve_dsl(erzya, {"YA": "ae"}), "mordva-erzä")

    def test_excluded_disharmony_policy_is_not_registered_as_dsl(self) -> None:
        for word in ["мөстәкыйль"]:
            with self.subTest(word=word):
                for label in ("N", "RL"):
                    dsl = convert_for_annotation_dsl(word, label)
                    self.assertNotIn("DISHARMONY", dsl)

    def test_russian_sign_before_glide_is_deterministic(self) -> None:
        cases = [
            ("компьютер", "kompyuter"),
            ("нью-йорк", "nʼyu-york"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "RL")
                self.assertEqual(dsl, expected)
                self.assertNotIn("RUS_SIGN", dsl)

        self.assertEqual(convert_for_annotation_dsl("барьер", "RL"), "baryer")

    def test_russian_soft_sign_is_deterministic(self) -> None:
        cases = [
            ("роль", "rolʼ"),
            ("культура", "kulʼtura"),
            ("секретарь", "sekretarʼ"),
            ("автомобиль", "avtomobilʼ"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "RL")
                self.assertEqual(dsl, expected)
                self.assertNotIn("RUS_SIGN", dsl)

    def test_arabic_persian_g_hard_sign_and_k_hard_sign_are_general_rules(self) -> None:
        cases = [
            ("мәгънә", "mäğnä"),
            ("игътибар", "iğtibar"),
            ("тәкъдим", "täqdim"),
            ("микъдар", "miqdar"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertNotIn("{{", convert_for_annotation_dsl(word, "N"))

    def test_native_g_follows_immediate_right_vowel_when_available(self) -> None:
        cases = [
            ("аергыч", "ayırğıç"),
            ("куелган", "quyılğan"),
            ("тыелган", "tıyılğan"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)

    def test_disputed_front_g_suffixes_remain_plain_without_policy_dsl(self) -> None:
        for word, expected in [
            ("биргән", "birgän"),
            ("эшләргә", "eşlärgä"),
        ]:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertNotIn("{{", convert_for_annotation_dsl(word, "N"))

    def test_native_u_before_vowel_uses_pdf_plain_spelling(self) -> None:
        cases = [
            ("буа", "bua"),
            ("буар", "buar"),
            ("буын", "buın"),
            ("булуы", "buluı"),
            ("атуы", "atuı"),
            ("куыш", "quış"),
            ("юа", "yua"),
            ("юу", "yuu"),
            ("китүе", "kitüe"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "N")
                self.assertEqual(dsl, expected)
                self.assertNotIn("{{", dsl)

    def test_removed_rule_is_rejected(self) -> None:
        with self.assertRaises(DslError):
            parse_dsl("qor{{HAMZA|omit=|preserve=ʼ}}än")

    def test_verified_hamza_families_preserve_plain_apostrophe(self) -> None:
        cases = [
            ("иэтиляф", "iʼtiläf", "iʼtilaf"),
            ("яэҗүҗ", "yäʼcüc", "yäʼcüc"),
            ("мәэҗүҗ", "mäʼcüc", "mäʼcüc"),
            ("маэмай", "maʼmay", "maʼmay"),
            ("таэмин", "täʼmin", "täʼmin"),
            ("тәэмин", "täʼmin", "täʼmin"),
            ("тәэсир", "täʼsir", "täʼsir"),
            ("тәэсис", "täʼsis", "täʼsis"),
            ("тәэкид", "täʼkid", "täʼkid"),
            ("мөэмин", "möʼmin", "möʼmin"),
            ("мәэзүн", "mäʼzün", "mäʼzün"),
            ("маэзун", "maʼzun", "maʼzun"),
            ("мээмүриятләрендә", "meʼmüriätlärendä", "meʼmüriätlärendä"),
            ("мөәллифләре", "möʼällifläre", "möʼällifläre"),
            ("мөэллифнең", "möʼellifneñ", "möʼellifneñ"),
            ("тәэссорат", "täʼssorat", "täʼssorat"),
            ("төэмин", "töʼmin", "töʼmin"),
            ("мәсьәлә", "mäsʼälä", "mäsʼälä"),
            ("мәсьүлиятне", "mäsʼüliätne", "mäsʼüliätne"),
            ("җөрьәт", "cörʼät", "cörʼät"),
            ("коръән", "qorʼän", "korʼän"),
            ("көрьән", "qörʼän", "qörʼän"),
            ("куръәнә", "qurʼänä", "qurʼänä"),
            ("тәэминатның", "täʼminatnıñ", "täʼminatnıñ"),
            ("тәэминләү", "täʼminläw", "täʼminläw"),
            ("тәэсирләү", "täʼsirläw", "täʼsirläw"),
            ("тәэсирендә", "täʼsirendä", "täʼsirendä"),
            ("мәсьәләләрендәге", "mäsʼälälärendäge", "mäsʼälälärendäge"),
            ("мөэминова", "möʼminova", "möʼminova"),
            ("мөэминованың", "möʼminowanıñ", "möʼminovanıñ"),
        ]
        for word, native, loanword in cases:
            for label, expected in (("N", native), ("RL", loanword)):
                with self.subTest(word=word, label=label):
                    self.assertEqual(convert_for_annotation(word, label), expected)
                    dsl = convert_for_annotation_dsl(word, label)
                    self.assertEqual(dsl, expected)
                    self.assertFalse(parse_dsl(dsl).has_choices)
            with self.subTest(word=word, label="U"):
                self.assertEqual(annotation_suggestion(word, "U"), loanword)

    def test_hamza_preserves_case_and_hyphen_components(self) -> None:
        cases = [
            ("Коръән", "Qorʼän"),
            ("КОРЪӘН", "QORʼÄN"),
            ("коръән-кәримнең", "qorʼän-kärimneñ"),
            ("мөэмин-мөэминә", "möʼmin-möʼminä"),
            ("әл-коръән", "äl-qorʼän"),
        ]
        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_hamza_is_not_inferred_from_arbitrary_signs_or_e(self) -> None:
        for word, expected in [
            ("поэма", "poema"),
            ("мәсәлән", "mäsälän"),
            ("мәгънә", "mäğnä"),
            ("игътибар", "iğtibar"),
            ("тәкъдим", "täqdim"),
            ("микъдар", "miqdar"),
        ]:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_cilquar_stem_uses_pdf_plain_spelling(self) -> None:
        cases = [
            ("җилкуар", "cilquar"),
            ("җилкуарлык", "cilquarlıq"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "N")
                self.assertEqual(dsl, expected)
                self.assertNotIn("{{", dsl)

    def test_taufiq_uses_reviewed_front_vowel_in_names_and_inflections(self) -> None:
        for word, expected in (
            ("тәүфикъ", "täüfiq"),
            ("тәүфикъка", "täüfiqqa"),
            ("тәүфыйкъ", "täüfıyq"),
            ("тәүфыйксызлыкта", "täüfıyqsızlıqta"),
        ):
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)

    def test_native_u_before_e_keeps_existing_e_glide_rule(self) -> None:
        self.assertEqual(convert_for_annotation("куелган", "N"), "quyılğan")

    def test_native_ya_u_glide_is_deterministic(self) -> None:
        cases = [
            ("буяу", "buyaw"),
            ("яуган", "yawğan"),
            ("уяу", "uyaw"),
            ("җәяү", "cäyäw"),
            ("төяү", "töyäw"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertNotIn("{{", convert_for_annotation_dsl(word, "N"))


if __name__ == "__main__":
    unittest.main()

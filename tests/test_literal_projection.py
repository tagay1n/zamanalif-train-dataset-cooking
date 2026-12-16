import unittest

from tatar_preannotator.literal_projection import literal_source_view


class LiteralProjectionTests(unittest.TestCase):
    def test_notation_repairs_require_the_reviewed_context(self):
        for source, expected in (
            ("92-201-900 ΟΠ МР 92-049", "92-201-900 OP МР 92-049"),
            ("(TACC) Минск паровоз", "(TASS) Минск паровоз"),
            ("XYIII, XYII, XIX гасырларда", "XVIII, XVII, XIX гасырларда"),
            ("[е/э], [y], [ү]", "[е/э], [u], [ү]"),
            ("[й] авазы, [y] һәм [а] авазлары", "[й] авазы, [u] һәм [а] авазлары"),
            ("лексик мәгънәсе 2.1 3 H 1", "лексик мәгънәсе 2.1 3 N 1"),
            ("Сүз төркемнәре 4.1 4 H 1", "Сүз төркемнәре 4.1 4 N 1"),
            ("Орфоэпик нормалар 9.1 2 H 1", "Орфоэпик нормалар 9.1 2 N 1"),
            ("Лексик нормалар 9.2 3 H 1", "Лексик нормалар 9.2 3 N 1"),
            ("Грамматик нормалар 9.3 4 H 1", "Грамматик нормалар 9.3 4 N 1"),
            ("Зарифуллина Μ.Χ.", "Зарифуллина M.X."),
            ("Клянчино ΦΑΠ", "Клянчино FAP"),
            ("Советлар Союзы Герое Α.Π.", "Советлар Союзы Герое A.P."),
            ("Гыйльметдинов, Α.Π.", "Гыйльметдинов, A.P."),
        ):
            with self.subTest(source=source):
                actual = literal_source_view(source)
                self.assertEqual(actual, expected)
                self.assertEqual(len(actual), len(source))
                self.assertEqual(literal_source_view(actual), actual)
        unrelated = "К(П)ФУ VOIGES ΟΠ TACC XYIII XYII [y] Μ.Χ. ΦΑΠ Α.Π. Ф30 (/V)"
        unrelated += " 2.1 3 H 1 [y] һәм [а]"
        self.assertEqual(literal_source_view(unrelated), unrelated)

    def test_reviewed_mixed_scripts_preserve_offsets_and_unrelated_uses(self):
        for source, expected in (
            ("ГОСТ P 59292-2021", "ГОСТ R 59292-2021"),
            ("ГОСТ P 12345-2021, P i", "ГОСТ P 12345-2021, P i"),
            ("№ MMB-7-8/164 боерыгы", "№ MMV-7-8/164 боерыгы"),
            ("ΤΠ РСЧСның җирле звеносы", "TP РСЧСның җирле звеносы"),
            ("Кузнецов Ю. Ε.,", "Кузнецов Ю. Y.,"),
            ("ΤΡ Президенты Указы", "TR Президенты Указы"),
            ('Телефон номерлары "ACO-4"', 'Телефон номерлары "ASO-4"'),
            ("CCP Союзының", "SSR Союзының"),
            ("(Эстония CCP).", "(Эстония SSR)."),
            ("CCP, CCCP, ACO-4, ΤΡ, Ε.", "CCP, CCCP, ACO-4, ΤΡ, Ε."),
            ("aepyча җентекле рәвештә", "аеруча җентекле рәвештә"),
            ("яктыртуны aepy вакытында", "яктыртуны аеру вакытында"),
            ("«Карамалы Tay шәһәр", "«Карамалы Тау шәһәр"),
            ("Hурлат муниципаль районы", "Нурлат муниципаль районы"),
            ("А.С. Coзинов тарафыннан", "А.С. Созинов тарафыннан"),
            ("Coзинов, Co., А.С. Coзинова", "Coзинов, Co., А.С. Coзинова"),
            ("Tay, aepy, aepyча, Hурлат", "Tay, aepy, aepyча, Hурлат"),
            ("Александр Pap.", "Александр Rar."),
            ("(P. Батулла)", "(R. Батулла)"),
            ("MMB-7-8/123, ΤΠ, Pap, P.", "MMB-7-8/123, ΤΠ, Pap, P."),
            ("MTC бухгалтериясеннән", "MTS бухгалтериясеннән"),
            ("CCCP Совнаркомы", "SSSR Совнаркомы"),
            ("TACCP мәгариф", "TASSR мәгариф"),
            ("TP мөселманнары", "TR мөселманнары"),
            ("МКУ TP AMP", "МКУ TR AMR"),
            ("TP КоАП", "TR КоАП"),
            ("хезмәтнең TP идарәсе", "хезмәтнең TR идарәсе"),
            ("TACСРда авыл хуҗалыгы", "TASСРда авыл хуҗалыгы"),
            ('"THB"да реклама', '"TNV"да реклама'),
            ("ΡΦ ΧΤΦΑ ТТБ", "RF XTFA ТТБ"),
            ("K. Нәҗми, K. Иванов", "Q. Нәҗми, K. Иванов"),
            ("шул зyp хәзинәне", "шул zur хәзинәне"),
            ("бигрәк TƏ артиллерия", "бигрәк TÄ артиллерия"),
            ("Гыйльметдинова Α.", "Гыйльметдинова A."),
            ("зyp TƏ Α. Β.", "зyp TƏ Α. Β."),
            ("B Хәбисламов, Комаров B. И.", "W Хәбисламов, Комаров V. И."),
            ("Тюкенеев H. H.", "Тюкенеев N. N."),
            ("C. Сүнчәләй, H. Думави", "S. Сүнчәләй, N. Думави"),
            ("документлар:\nT/c", "документлар:\nT/s"),
            ("Тенишев, 1987, c.135-137", "Тенишев, 1987, s.135-137"),
            ("Öztürk həm Taylan", "Öztürk häm Taylan"),
            ("həp агрегатка", "här агрегатка"),
            ("һəp категориясе", "här категориясе"),
            ("балдызга һəp дүртәүләребездән", "балдызга här дүртәүләребездән"),
            ("юмартлык, cабырлык", "юмартлык, sабырлык"),
            ("мәгънәле cүз ул", "мәгънәле sүз ул"),
            ("Конгоның ΜΗΛΛΗ герое", "Конгоның MİLLİ герое"),
            ("COBET АЗЕЕВСКОГО", "SOVET АЗЕЕВСКОГО"),
            ("COBET Нижнеалькеевского", "SOVET Нижнеалькеевского"),
            ("һәp төрле", "här төрле"),
            ("hәp төрле", "här төрле"),
            ("hәp эшченең", "här эшченең"),
            ("hәp гражданнан", "här гражданнан"),
            ("һәp әгъзасына", "här әгъзасына"),
            ("ǝ иҗтимагый", "ä иҗтимагый"),
            ("ǝ инвесторлар", "ä инвесторлар"),
            ("ǝ Россия Федерациясе территориясенә", "ä Россия Федерациясе территориясенә"),
            ("ǝ фольклор", "ä фольклор"),
            ("ǝ ревизия", "ä ревизия"),
            ("формалаштырылган copay", "формалаштырылган soraw"),
            ("copay биргәч", "soraw биргәч"),
            ("уртача күрсәткечләp", "уртача күрсәткечләр"),
            ("карay буенча", "карау буенча"),
            ("караy белән", "карау белән"),
            ("чикләрендә караy", "чикләрендә карау"),
            ("караy нәтиҗәләре", "карау нәтиҗәләре"),
            ("буржуазиясе apaсында", "буржуазиясе арасында"),
            ("таянып Караp", "таянып Карар"),
            ("караp кабул итү", "карар кабул итү"),
            ("Kpeдит кооперациясе", "Кредит кооперациясе"),
            ("карay, караy, Караp, apaсында", "карay, караy, Караp, apaсында"),
            ("сopay кергән", "soraw кергән"),
            ("9 ae эчендә", "9 ае эчендә"),
            ("cy башнялары", "su башнялары"),
            ("cy җайланмалары", "su җайланмалары"),
            ("бишмәт BƏ алъяпкычының", "бишмәт WÄ алъяпкычының"),
            ("канәгатьләнерлек, BƏ бер-берен", "канәгатьләнерлек, WÄ бер-берен"),
            ("галәйһи BƏ сәлләм", "галәйһи WÄ сәлләм"),
            ("Cовет чоры", "Sовет чоры"),
        ):
            with self.subTest(source=source):
                actual = literal_source_view(source)
                self.assertEqual(actual, expected)
                self.assertEqual(len(actual), len(source))
                self.assertEqual(literal_source_view(actual), actual)
        other = "MTC CCCP TACCP THB T/c C. H. B. Smith, həm, һəp дүртәүләребездән"
        other += " ǝ, COBET, hәp, һәp, 9 ae, copay, сopay"
        other += " TP AMP, TP, AMP"
        other += " BƏ, cy, ΜΗΛΛΗ, cүз, cабырлык"
        self.assertEqual(literal_source_view(other), other)

    def test_reviewed_initials_and_quotations_keep_source_offsets(self):
        for source, expected in (
            ("Раtrie rесоnnassainte", "Patrie reconnassainte"),
            ("Гафур Koләхмәтев", "Гафур Коләхмәтев"),
            ("⁸Aca Ehoшафатның", "⁸Asa Еһошафатның"),
            ("B. Киршон, P. Ишморат, H. Исәнбәт", "V. Киршон, R. Ишморат, N. Исәнбәт"),
            ("Климов A. C. (", "Климов A. S. ("),
            ("Любов C. H., Максимов H. M.", "Любов S. N., Максимов N. M."),
            ("Моисеев E. B., Сабатеева H. П.", "Моисеев Y. V., Сабатеева N. П."),
            ("Л. E. Кертман", "Л. Y. Кертман"),
            ("E. A. Фурцева", "Y. A. Фурцева"),
            ("P.P. Шәмсетдинова", "R.R. Шәмсетдинова"),
            ("P. Фәйзуллинның", "R. Фәйзуллинның"),
            ("H. B. Гогольнең", "N. V. Гогольнең"),
            ("P. Вәлиева, M. X. Вәлиев", "R. Вәлиева, M. X. Вәлиев"),
            ("Ф. P. Шәй-хиева, P. A. Юсуповка", "Ф. R. Шәй-хиева, R. A. Юсуповка"),
            ("проживавшие B Казани", "проживавшие V Казани"),
            ("а сарреШа җырлана", "а сарреша җырлана"),
            ("may култыгы", "taw култыгы"),
            ("кешеләр юуy эшендә", "кешеләр юуу эшендә"),
        ):
            with self.subTest(source=source):
                actual = literal_source_view(source)
                self.assertEqual(actual, expected)
                self.assertEqual(len(actual), len(source))
                self.assertEqual(literal_source_view(actual), actual)
        unrelated = "Токранов И. 3. H. B. Smith, E. coli, Aca, may, Коmms"
        unrelated += " E. A. Smith, P.P. Smith, P. Smith"
        self.assertEqual(literal_source_view(unrelated), unrelated)

    def test_reviewed_ocr_lookalikes_keep_token_offsets(self):
        source = "Хәbәрнамәне һəм мəктəп; хәbәрне; ѵз-ѵзләрен."
        expected = "Хәбәрнамәне һәм мәктәп; хәbәрне; үз-үзләрен."
        self.assertEqual(literal_source_view(source), expected)
        self.assertEqual(len(source), len(expected))

    def test_reviewed_paper_spelling_projects_only_the_exact_token(self):
        source = "«Қәгазь», Қәгазьләр, Қыелышта, аҚәгазь."
        expected = "«Кәгазь», Қәгазьләр, Қыелышта, аҚәгазь."
        self.assertEqual(literal_source_view(source), expected)
        self.assertEqual(len(source), len(expected))

    def test_reviewed_conjunction_is_exact_and_preserves_offsets(self):
        source = "Миләүшә ћәм Рамиль; «ћәм». Шићапова, ћәмнең, аћәм, ћәм_2, Ћәм."
        expected = "Миләүшә hәм Рамиль; «hәм». Шићапова, ћәмнең, аћәм, ћәм_2, Ћәм."
        self.assertEqual(literal_source_view(source), expected)
        self.assertEqual(len(source), len(expected))
        self.assertEqual(literal_source_view(expected), expected)

    def test_celsius_units_preserve_spacing_offsets_and_latin_sources(self):
        for source, expected in (
            ("37 °С; 140°С.", "37 °C; 140°C."),
            ("−10 ° С; 20°\u00a0С", "−10 ° C; 20°\u00a0C"),
            ("37 °C; 140°C.", "37 °C; 140°C."),
            ("ХІХ: 37 °С", "XIX: 37 °C"),
        ):
            with self.subTest(source=source):
                self.assertEqual(literal_source_view(source), expected)
                self.assertEqual(len(source), len(expected))
                self.assertEqual(literal_source_view(expected), expected)

    def test_geography_words_initials_and_other_symbols_are_unchanged(self):
        for source in (
            "55°С.Ш.", "55° С.ш.", "55°С. Ш.", "55°СШ",
            "С. Сәгать", "°Сүз", "°С_", "°С2", "°с", "CuO; H_2SO_4",
        ):
            with self.subTest(source=source):
                self.assertEqual(literal_source_view(source), source)

    def test_metre_projection_applies_to_undotted_units_after_numbers(self):
        for source, expected in (
            ("550 м; 0,3\tм; (50 м)", "550 m; 0,3\tm; (50 m)"),
            ("100 м.оз.; 5 мм; м хәрефе", "100 м.оз.; 5 мм; м хәрефе"),
        ):
            with self.subTest(source=source):
                actual = literal_source_view(source)
                self.assertEqual(actual, expected)
                self.assertEqual(len(actual), len(source))

    def test_bibliographic_references_preserve_spacing_and_offsets(self):
        for source, expected in (
            ("[13, б. 114–115]", "[13, b. 114–115]"),
            ("[17; 113-114б.]", "[17; 113-114b.]"),
            ("[шунда ук, б. 322]", "[шунда ук, b. 322]"),
            ("(т. 1, б. 247)", "(t. 1, b. 247)"),
            ("[13, б. пункт] (т. 1, б. пункт)", "[13, б. пункт] (т. 1, б. пункт)"),
        ):
            with self.subTest(source=source):
                actual = literal_source_view(source)
                self.assertEqual(actual, expected)
                self.assertEqual(len(actual), len(source))
                self.assertEqual(literal_source_view(actual), actual)

    def test_dashed_and_quoted_list_labels_preserve_their_punctuation(self):
        for source, expected in (
            ("Исемлек:\n- а) беренче;\n— д) икенче.", "Исемлек:\n- a) беренче;\n— d) икенче."),
            ('Өстәргә:\n"е) адрес"', 'Өстәргә:\n"e) адрес"'),
            ("Әйберләр: а — чүкеч; б – аслык.", "Әйберләр: a — чүкеч; b – аслык."),
            ("Сүз эчендә а — кирәк", "Сүз эчендә а — кирәк"),
        ):
            with self.subTest(source=source):
                self.assertEqual(literal_source_view(source), expected)

    def test_reviewed_house_numbers_preserve_case_and_punctuation(self):
        for source, expected in (
            ("Коммунистлар ур., 27В йорт", "Коммунистлар ур., 27V йорт"),
            ("Дуслык ур., 25А.й. (авыл клубы бинасы)", "Дуслык ур., 25A.y. (авыл клубы бинасы)"),
            ("Нариманов ур., 47/а йорт", "Нариманов ур., 47/a йорт"),
            ("Гафиятуллин урамы, 3А; Гафиятуллин урамы, 3а", "Гафиятуллин урамы, 3A; Гафиятуллин урамы, 3a"),
            ("27В; 25А.й.; 47/а", "27В; 25А.й.; 47/а"),
        ):
            with self.subTest(source=source):
                actual = literal_source_view(source)
                self.assertEqual(actual, expected)
                self.assertEqual(len(actual), len(source))

    def test_table_row_number_markers_preserve_spacing_and_punctuation(self):
        source = "№ п/п\n№ № п/п\nN\tп/п\nп/п; AN п/п"
        expected = "№ p/p\n№ № p/p\nN\tp/p\nп/п; AN п/п"
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_reviewed_numbered_forms_keep_digits_and_token_offsets(self):
        source = "ДЧ-2015нең, 3М-4М, Д219мм ГНД-сыннан, Горький ур.: 2адан-18гә, июлендәге152-ФЗ."
        expected = "DÇ-2015нең, 3M-4M, D219mm ГНД-сыннан, Горький ур.: 2adan-18gä, июлендәге152-FZ."
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_reviewed_administrative_abbreviations_preserve_internal_dots(self):
        source = "Ф.И.О., ш.т.п.; ФИО, штп; сүзФ.И.О."
        expected = "F.İ.O., ş.t.p.; ФИО, штп; сүзФ.И.О."
        self.assertEqual(literal_source_view(source), expected)

    def test_and_others_preserves_written_dots_spaces_and_case(self):
        source = "Һ.б. һ. б һ.б.лар һ.б.ш. һ.б.ш һ.б. шушы Һ.Б. һ.башка"
        expected = "H.b. h. b h.b.лар h.b.ş. h.b.ş h.b. шушы Һ.Б. һ.башка"
        self.assertEqual(literal_source_view(source), expected)
        self.assertEqual(len(source), len(expected))

    def test_figure_panel_references_project_only_panel_letters(self):
        source = "(рәс. 103, б); (рәс. 111, а, б); (111, а, б)"
        expected = "(рәс. 103, b); (рәс. 111, a, b); (111, а, б)"
        self.assertEqual(literal_source_view(source), expected)

    def test_reviewed_manuscript_notes_preserve_brackets_and_folio_numbers(self):
        source = "(16-2а кәгазьләр); [лакуна] (б. 5–4а); 5–4а; лакуна"
        expected = "(16-2a кәгазьләр); [lakuna] (b. 5–4a); 5–4а; лакуна"
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_reviewed_grammar_examples_preserve_notation(self):
        source = "(-ы/-е; -сы/-се), -ай/-әй дифтонгы; -ай/-әй"
        expected = "(-ı/-e; -sı/-se), -ay/-äy дифтонгы; -ай/-әй"
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_reviewed_dialect_examples_preserve_written_notation(self):
        source = r"Тирән тел арты қ, ғ, х тартыклары; -сығыз кушымчасы; \]ө\] авазларының"
        expected = r"Тирән тел арты q, ğ, x тартыклары; -sığız кушымчасы; \]ö\] авазларының"
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_order_number_suffix_preserves_identifier_separators(self):
        source = "344/пр номерлы боерыгы; 01-05/52-пр номерлы боерыгына; 344/пр номерлы карар"
        expected = "344/pr номерлы боерыгы; 01-05/52-pr номерлы боерыгына; 344/пр номерлы карар"
        self.assertEqual(literal_source_view(source), expected)

    def test_tariff_decision_numbers_preserve_marker_and_separators(self):
        source = "№ 10-171/кс карары; № 5-53/тэ карарына; 5-53/тэ; № 10-171/кс төзелеше"
        expected = "№ 10-171/ks карары; № 5-53/te карарына; 5-53/тэ; № 10-171/кс төзелеше"
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_decree_numbers_preserve_prefix_order(self):
        source = "ПУ-1129 номерлы Указы; № УП-572 Указы; ПУ-543 номерлы боерыгы"
        expected = "PU-1129 номерлы Указы; № UP-572 Указы; ПУ-543 номерлы боерыгы"
        self.assertEqual(literal_source_view(source), expected)

    def test_reviewed_document_identifiers_preserve_digits_and_separators(self):
        source = "№ММВ-7-6/529; ФС77-60244; П/103; П/1030"
        expected = "№MMV-7-6/529; FS77-60244; P/103; П/1030"
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_reviewed_administrative_references_keep_prefix_letters_and_spacing(self):
        source = "№ММВ-7-8 / 164 @; УЛ-1821; УП-21; ПГ-5; УП-210"
        expected = "№MMV-7-8 / 164 @; UL-1821; UP-21; PG-5; УП-210"
        self.assertEqual(literal_source_view(source), expected)

    def test_reviewed_transport_codes_preserve_hyphens_and_context(self):
        source = "М-7 «Волга», Р-239 автомобиль юлына; ДТ-54; Іб-техник категорияле; М-7"
        expected = "M-7 «Волга», R-239 автомобиль юлына; DT-54; Ib-техник категорияле; М-7"
        self.assertEqual(literal_source_view(source), expected)

    def test_reviewed_zoning_codes_preserve_category_text(self):
        source = "Ж1 «Шәхси торак төзелеше зонасы»; Д1- эшлекле; П4 класслы; П4"
        expected = "J1 «Шәхси торак төзелеше зонасы»; D1- эшлекле; P4 класслы; П4"
        self.assertEqual(literal_source_view(source), expected)

    def test_reviewed_legal_and_numeric_labels_preserve_source_notation(self):
        source = '«г», «з» пунктчаларында; No п/п; “5”ле куела; “5”ле саналган'
        expected = '«g», «z» пунктчаларында; No p/p; “5”le куела; “5”ле саналган'
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_thermocouple_sensitivities_preserve_restored_numbers(self):
        source = "500°C; *а =* 5,3·10⁻⁵ В/град.; 6·10⁻⁶ В/град; 7·10⁻⁶ В/град"
        expected = "500°C; *a =* 5,3·10⁻⁵ V/grad.; 6·10⁻⁶ V/grad; 7·10⁻⁶ В/град"
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_restored_law_and_exam_labels_preserve_code_digits(self):
        source = 'Законы 45-ЗРТ; «С1, С2, С3, С4» биремнәренә; 45-3РТ'
        expected = 'Законы 45-ZRT; «C1, C2, C3, C4» биремнәренә; 45-3РТ'
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_reviewed_radiation_units_keep_written_spacing_and_punctuation(self):
        source = "0,06 мкЗв/сәг.; 0,3 мкЗв/сәг.; 200 Бк/куб. м"
        expected = "0,06 mkZv/säğ.; 0,3 mkZv/säğ.; 200 Bk/kub. m"
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_reviewed_formula_labels_preserve_operators_and_spacing(self):
        source = "П(ПКОki) - критерий; $$Сд=Зф/Зп *100%$$; Сд=Зф/Зп *100%"
        expected = "P(PKOki) - критерий; $$Sd=Zf/Zp *100%$$; Сд=Зф/Зп *100%"
        actual = literal_source_view(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), len(source))

    def test_planned_inspection_counts_use_paired_formula_labels(self):
        source = "А1- агымдагы елда; В- узган елда үткәрелгән планлы рейдлар; В1- агымдагы елда планлы рейдлар"
        expected = "A1- агымдагы елда; B- узган елда үткәрелгән планлы рейдлар; B1- агымдагы елда планлы рейдлар"
        self.assertEqual(literal_source_view(source), expected)
        self.assertEqual(literal_source_view("В. В1- класс"), "В. В1- класс")

"""Apply reviewed compact spellings of Cyrillic ия."""

import re


_CYRILLIC_COMPONENT = re.compile(r"[а-яёәөүҗңһ]+(?:\xad[а-яёәөүҗңһ]+)*")
_CYRILLIC_IYA = re.compile(r"и\xad*я")
_LATIN_IYA = re.compile(r"[iİ](?:[yY][aäAÄ]|[äÄ])")
_INFLECTIONS = frozenset({
    "ара", "күләм", "ви", "гә", "га", "гезгә", "дә", "дәге", "дән", "да", "дан", "дэ",
    "дәшләре", "дәшләренә", "дәре", "доре", "дәр", "де",
    "не", "нең", "нен", "нец", "ны", "ның", "нән", "нан", "неке", "некенә", "неме",
    "чә", "дәй", "сне", "снең", "снән", "ссен", "сы", "сый", "сым", "сең", "семе", "седә", "седәге",
    "сегә", "сесенең", "ме",
    "лотгерде", "лөргө",
    "мне", "мнең", "ң", "ңә", "ңне", "ңнең",
})
_PRODUCTIVE_ENDING = re.compile(r"(?:л[аәыеию]|без|с[еы](?:$|н(?:$|[әднегы])|з)|ч[е](?:$|[лснбгд])|дәге)")
# These short forms can contain a verbal ending or a separate lexical stem.
_AMBIGUOUS_BASES = frozenset({"дия", "кия", "сия", "тия"})
_REVIEWED_HYPHENATED_BASES = frozenset({"профес-сия", "гаран-тия"})
_REVIEWED_STEM_ENDINGS = frozenset({
    ("азия", "дәме"), ("бирмия", "чәкләр"), ("венгрия", "ден"),
    ("гарәбия", "е"), ("гафия", "т"), ("гафия", "тов"), ("гафия", "товка"),
    ("гатия", "т"), ("гатия", "тов"), ("гатия", "тулла"), ("гатия", "туллина"),
    ("гафия", "туллин"), ("гафия", "туллина"), ("гафия", "туллинга"), ("гафия", "туллиннан"),
    ("гомумия", "мез"),
    ("гыйния", "т"), ("гыйния", "тов"), ("гыйния", "това"), ("гыйния", "товның"),
    ("гыйния", "тулла"), ("гыйния", "туллин"), ("гыйния", "туллина"),
    ("дания", "л"),
    ("дия", ""), ("дия", "нәт"), ("дия", "р"), ("дия", "рбез"), ("дия", "ргә"), ("дия", "ргәме"),
    ("дия", "рлек"), ("дия", "рләр"), ("дия", "рмен"), ("дия", "рсез"), ("дия", "рсен"),
    ("дия", "рсең"), ("дия", "рәк"), ("дия", "се"), ("дия", "сез"), ("дия", "чәк"),
    ("инвентаризация", "әү"), ("ингамия", "нә"),
    ("ия", "к"), ("ия", "кле"), ("ия", "кләре"),
    ("ия", "ге"), ("ия", "ген"), ("ия", "генә"), ("ия", "гендә"), ("ия", "генең"),
    ("ия", "мез"), ("ия", "седер"),
    ("италия", "д"), ("кария", "сына"), ("категория", "неә"), ("раушания", "м"),
    ("кия", ""), ("кия", "м"), ("кия", "сең"), ("кия", "ләр"), ("кия", "ргә"),
    ("кәйфия", "ти"),
    ("коръәния", "и"), ("малия", "и"),
    ("революция", "енә"), ("россия", "һәм"), ("функция", "ес"),
    ("тия", ""), ("тия", "р"), ("тия", "ргә"), ("тия", "рләр"), ("тия", "сен"), ("тия", "чәген"),
    ("тәрбия", "бирүче"), ("тәрбия", "и"), ("тәрбия", "лэп"), ("тәрбия", "лүәдә"),
    ("тәрбия", "тел"), ("тәрбия", "ханә"),
    ("сәмәвия", "мыза"), ("төзия", "чәк"), ("җәгърәфия", "и"),
    ("энергия", "нәтиҗәлелеген"),
})
_REVIEWED_STEM_TAILS = {
    "айния": "т", "ахия": "р", "әхия": "ров", "бахтия": "р", "бәхтия": "р", "бия": "баш",
    "галия": ("бану", "кбер"), "гиния": "т", "гыйкия": "туллин",
    "дия": ("нов", "ров"), "зия": ("рат", "рәт", "рэт", "тдин"), "идия": "т", "илия": "т",
    "ихтия": ("җ", "ж", "р", "т"), "ия": "баш", "камия": "р", "кәүҗия": "к", "кәүжия": "к",
    "кия": "метдин", "махия": "нов", "миндия": "р", "мирсия": "п", "мия": ("кә", "ссәр", "ссар"),
    "мөхия": "р", "мөхәммәдия": "ров", "нурия": ("кәй", "кәем"),
    "рия": ("зат", "зият", "сәт"), "риязия": "т",
    "суфия": "бикә", "сәхтия": "н",
    "фәния": "р", "хасия": "тулла", "хәсия": "нов", "хәрфия": "н", "хия": "нәт", "хөсния": "р",
    "хушия": "т",
    "һидия": "т", "һия": "ни", "әдия": "тулл",
}
_COMPACT_IYAT_BASES = frozenset({
    "васия", "гамәлия", "гарәбия", "голүвия", "гомумия", "гомуминсания",
    "диния", "зарурия", "заһирия", "зиһния", "илаһия", "иләһия",
    "инсания", "исламия", "иҗадия", "кабилия", "камилия", "каумия", "кодсия", "коллия",
    "кәфия", "маһия", "миллия", "мохтария", "мохтәрия", "мәдиния", "мәсгудия",
    "мәсьүлия", "мәҗбүрия", "мээмүрия", "мөфтия", "мөхтәрия", "нәзария", "рухания",
    "рәүҗия", "сәляхия",
    "төркия", "фагыйлия", "фәгалия", "хасия", "хиссия", "хосусия", "хәкимия",
    "хәмия", "хөрия", "хөррия", "шәхсия", "җаһилия", "әбәдия", "әксәрия",
    "әһмия", "өһәмия",
})


def stem_iya_slots(source: str) -> tuple[tuple[int, str | None], ...]:
    """Locate each Cyrillic ия and give the vowel for a compact spelling."""
    slots = []
    source = source.lower()
    for component in _CYRILLIC_COMPONENT.finditer(source):
        word = component.group()
        for match in _CYRILLIC_IYA.finditer(word):
            base = word[:match.end()].replace("\xad", "")
            tail = word[match.end():].replace("\xad", "")
            joined_base = source[:component.start()] + base
            recognized = base not in _AMBIGUOUS_BASES or joined_base in _REVIEWED_HYPHENATED_BASES
            eligible = (base, tail) in _REVIEWED_STEM_ENDINGS or (
                recognized and (not tail or tail in _INFLECTIONS or bool(_PRODUCTIVE_ENDING.match(tail)))
            )
            # Follow the draft's predpriätie pattern in the reviewed loan
            # families, including prefixed forms and the observed typo.
            if tail.startswith("ти") and (base.endswith(("предприя", "мероприя")) or base == "предпия"):
                eligible = True
            if base == "крәстия" and tail.startswith("н"):
                eligible = True
            # The recorded ниятә appears where the text calls for «ниһаять».
            if base == "ния" and tail.startswith("т") and tail != "тә":
                eligible = True
            if base == "ия" and tail.startswith("р"):
                eligible = True
            if base == "кия" and tail.startswith(("ү", "в")):
                eligible = True
            # Name stems with -тулл- are reviewed in _REVIEWED_STEM_TAILS.
            if tail.startswith("т") and (
                (base in _COMPACT_IYAT_BASES and not tail.startswith("тулл")) or joined_base == "мил-лия"
                or base.endswith(
                    ("иминия", "көллия", "мәдәния", "нәшрия", "рухия", "хакимия", "шигърия",
                     "җөмһүрия", "җөмһурия", "жөмһүрия", "әкия", "әһәмия")
                )
            ):
                eligible = True
            reviewed_tail = _REVIEWED_STEM_TAILS.get(base)
            if reviewed_tail and tail.startswith(reviewed_tail):
                eligible = True
            # Preserve the ambiguous form ияме and the Uzbek surname ending.
            if (base, tail) == ("ия", "ме") or base == "алявия":
                eligible = False
            vowel = "ä" if eligible else None
            if (
                (base == "аллаһия" and tail.startswith("р"))
                or (base == "бадия" and tail.startswith("н"))
                or (base == "дания" and tail.startswith("р"))
                or (base == "имтия" and tail.startswith("з"))
                or (base == "ишния" and tail.startswith("з"))
                or (base in {"миргазия", "мирхазия"} and tail.startswith("н"))
                or (base == "намазния" and tail == "зга")
                or (base == "ния" and tail in {"з", "зов", "зый", "зкол", "зколый", "зкулидан"})
                or (base == "рия" and tail in {"з", "зус"})
                or (base == "суфия" and tail.startswith("н"))
                or (base == "сыйбия" and tail == "н")
                or (base in {"валия", "вәлия", "мадия"} and tail.startswith("ров"))
                or (base == "ширия" and tail.startswith("здан"))
                or (base == "ширния" and tail.startswith("з"))
                or (base == "һәфтия" and tail.startswith("к"))
                or source == "мияу-мияу"
            ):
                vowel = "a"
            slots.append((component.start() + match.end() - 1, vowel))
    return tuple(slots)


def compact_stem_iya(source: str, target: str) -> str:
    """Compact the Latin form when its ия sequences align unambiguously."""
    if not _CYRILLIC_IYA.search(source.lower()):
        return target
    slots = stem_iya_slots(source)
    if not any(vowel for _, vowel in slots):
        return target
    matches = list(_LATIN_IYA.finditer(target))
    if len(matches) != len(slots):
        return target
    for (_, vowel), match in reversed(list(zip(slots, matches, strict=True))):
        if vowel and len(match.group()) == 3:
            text = match.group()
            ending = vowel.upper() if text[-1].isupper() else vowel
            target = target[:match.start()] + text[0] + ending + target[match.end():]
    return target

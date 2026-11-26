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
    ("азия", "дәме"), ("венгрия", "ден"), ("гафия", "т"), ("гафия", "товка"),
    ("инвентаризация", "әү"),
    ("италия", "д"), ("категория", "неә"), ("раушания", "м"),
    ("революция", "енә"), ("россия", "һәм"), ("функция", "ес"),
    ("энергия", "нәтиҗәлелеген"),
})
_REVIEWED_SURNAME_TAILS = {"ахия": "ров", "әхия": "ров", "дия": "ров", "хәсия": "нов"}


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
            eligible = recognized and (
                not tail or tail in _INFLECTIONS or bool(_PRODUCTIVE_ENDING.match(tail))
                or (base, tail) in _REVIEWED_STEM_ENDINGS
            )
            # Follow the draft's predpriätie pattern in the reviewed loan
            # families, including prefixed forms and the observed typo.
            if tail.startswith("ти") and (base.endswith(("предприя", "мероприя")) or base == "предпия"):
                eligible = True
            if base == "крәстия" and tail.startswith("н"):
                eligible = True
            surname_tail = _REVIEWED_SURNAME_TAILS.get(base)
            if surname_tail and tail.startswith(surname_tail):
                eligible = True
            # Preserve the ambiguous form ияме and the inside of бияләй (mitten).
            if (base, tail) == ("ия", "ме") or (base == "бия" and tail.startswith("ләй")):
                eligible = False
            vowel = "ä" if eligible else None
            if (base == "макия" and tail.startswith("ж")) or source == "мияу-мияу":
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

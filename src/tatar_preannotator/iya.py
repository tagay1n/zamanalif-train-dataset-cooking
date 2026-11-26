"""Write Cyrillic stem-final -ия as -iä while retaining written endings."""

import re


_CYRILLIC_COMPONENT = re.compile(r"[а-яёәөүҗңһ]+(?:\xad[а-яёәөүҗңһ]+)*")
_CYRILLIC_IYA = re.compile(r"и\xad*я")
_LATIN_IYA = re.compile(r"[iİ](?:[yY][aäAÄ]|[äÄ])")
_INFLECTIONS = frozenset({
    "ара", "күләм", "ви", "гә", "га", "гезгә", "дә", "дәге", "дән", "да", "дан", "дэ",
    "не", "нең", "нен", "нец", "ны", "ның", "нән", "нан", "неке", "некенә", "неме",
    "чә", "дәй", "сне", "снең", "снән", "сы", "сый", "сым", "сең", "семе", "ме",
    "мне", "мнең", "ң", "ңә", "ңне", "ңнең",
})
_PRODUCTIVE_ENDING = re.compile(r"(?:л[аәыеию]|без|с[еы](?:$|н(?:$|[әднегы])|з)|ч[е](?:$|[лснбгд])|дәге)")
# These short forms can contain a verbal ending or a separate lexical stem.
_AMBIGUOUS_BASES = frozenset({"дия", "кия", "сия", "тия"})
_REVIEWED_HYPHENATED_BASES = frozenset({"профес-сия", "гаран-тия"})


def stem_iya_slots(source: str) -> tuple[tuple[int, bool], ...]:
    """Locate each Cyrillic ия and mark the recognized stem boundaries."""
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
                or (base, tail) == ("раушания", "м")
            )
            # Preserve the ambiguous form ияме and the inside of бияләй (mitten).
            if (base, tail) == ("ия", "ме") or (base == "бия" and tail.startswith("ләй")):
                eligible = False
            slots.append((component.start() + match.end() - 1, eligible))
    return tuple(slots)


def compact_stem_iya(source: str, target: str) -> str:
    """Compact the Latin form when its ия sequences align unambiguously."""
    if not _CYRILLIC_IYA.search(source.lower()):
        return target
    slots = stem_iya_slots(source)
    if not any(eligible for _, eligible in slots):
        return target
    matches = list(_LATIN_IYA.finditer(target))
    if len(matches) != len(slots):
        return target
    for (_, eligible), match in reversed(list(zip(slots, matches, strict=True))):
        if eligible and len(match.group()) == 3:
            text = match.group()
            vowel = "Ä" if text[-1].isupper() else "ä"
            target = target[:match.start()] + text[0] + vowel + target[match.end():]
    return target

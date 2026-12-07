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
from .reviewed_spellings import (
    OCCURRENCE_SPELLING_EXCEPTIONS,
    REVIEWED_STEM_SPELLINGS,
    WORD_SPELLING_EXCEPTIONS,
)
from .word_export import (
    CYRILLIC_RE,
    _char_conversion,
    _guess_hyphen_part_label,
    _surname_sequence_conversion,
    conversion_branches,
    convert_for_annotation,
    normalize_word,
)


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

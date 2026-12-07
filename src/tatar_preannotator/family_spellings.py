"""Transfer reviewed spelling changes across related word forms."""

from difflib import SequenceMatcher

from .conversion import DslError, parse_dsl
from .review_variants import ReviewedVariant, annotation_variants


def transfer_family_review(
    source_canonical: str,
    source_reviewed: str,
    source_variants: tuple[ReviewedVariant, ...],
    member_canonical: str,
) -> tuple[str, tuple[ReviewedVariant, ...]] | None:
    """Return the inherited spelling and variants when the review can be transferred."""
    collapsed = _collapsed_family_member_variant(
        source_canonical, source_reviewed, source_variants, member_canonical,
    )
    if collapsed is not None:
        return collapsed.zamanalif, (collapsed,)
    value = family_member_zamanalif(source_canonical, source_reviewed, member_canonical)
    if not value:
        return None
    variants = _family_member_variants(source_canonical, source_variants, member_canonical)
    if source_variants and not variants:
        return None
    return value, variants


def family_member_zamanalif(
    source_canonical: str,
    source_reviewed: str,
    member_canonical: str,
) -> str:
    """Transfer only manual edits contained in a family's shared Latin prefix."""
    if not source_canonical or not member_canonical:
        return ""
    if source_reviewed == source_canonical:
        return member_canonical
    if any("{{" in value for value in (source_canonical, source_reviewed, member_canonical)):
        return ""

    common_length = 0
    for source_char, member_char in zip(
        source_canonical,
        member_canonical,
        strict=False,
    ):
        if source_char != member_char:
            break
        common_length += 1
    if common_length == 0:
        return ""

    patches: list[tuple[int, int, str]] = []
    for tag, source_start, source_end, reviewed_start, reviewed_end in SequenceMatcher(
        None,
        source_canonical,
        source_reviewed,
        autojunk=False,
    ).get_opcodes():
        if tag == "equal":
            continue
        if source_start == source_end:
            if source_start >= common_length:
                continue
        elif source_end > common_length:
            continue
        patches.append(
            (source_start, source_end, source_reviewed[reviewed_start:reviewed_end])
        )
    if not patches:
        return ""

    result = member_canonical
    for start, end, replacement in reversed(patches):
        result = result[:start] + replacement + result[end:]
    try:
        parse_dsl(result)
    except DslError:
        return ""
    return result


def _family_member_variants(
    source_canonical_dsl: str,
    source_reviewed: tuple[ReviewedVariant, ...],
    member_canonical_dsl: str,
) -> tuple[ReviewedVariant, ...]:
    """Transfer focused-project edits for every matching policy rendering."""
    if not source_reviewed:
        return ()
    source_canonical = annotation_variants(source_canonical_dsl)
    member_canonical = annotation_variants(member_canonical_dsl)
    source_by_policy: dict[tuple[tuple[str, str], ...], tuple[str, str]] = {}
    for canonical, reviewed in zip(source_canonical, source_reviewed, strict=True):
        for policy in canonical.policies:
            source_by_policy[policy] = (canonical.zamanalif, reviewed.zamanalif)

    transferred: list[ReviewedVariant] = []
    for member in member_canonical:
        values: set[str] = set()
        for policy in member.policies:
            source = source_by_policy.get(policy)
            if source is None:
                return ()
            value = family_member_zamanalif(
                source[0],
                source[1],
                member.zamanalif,
            )
            if not value:
                return ()
            values.add(value)
        if len(values) != 1:
            return ()
        transferred.append(ReviewedVariant(values.pop(), member.policies))
    return tuple(transferred)


def _collapsed_family_member_variant(
    source_canonical_dsl: str,
    source_reviewed_dsl: str,
    source_variants: tuple[ReviewedVariant, ...],
    member_canonical_dsl: str,
) -> ReviewedVariant | None:
    """Transfer a one-variant lexical override to a safe family member."""
    if (
        len(source_variants) != 1
        or source_reviewed_dsl != source_variants[0].zamanalif
        or not parse_dsl(source_canonical_dsl).has_choices
    ):
        return None
    selected = source_variants[0]
    source_options = annotation_variants(source_canonical_dsl)
    source_option = next(
        (
            option
            for option in source_options
            if set(option.policies) & set(selected.policies)
        ),
        None,
    )
    if source_option is None:
        return None
    member_options = annotation_variants(member_canonical_dsl)
    member_option = next(
        (
            option
            for option in member_options
            if set(option.policies) & set(selected.policies)
        ),
        None,
    )
    if member_option is None:
        return None
    value = family_member_zamanalif(
        source_option.zamanalif,
        selected.zamanalif,
        member_option.zamanalif,
    )
    return ReviewedVariant(value, selected.policies) if value else None

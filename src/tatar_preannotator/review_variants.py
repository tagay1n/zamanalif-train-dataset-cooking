"""Policy-specific spellings used in annotation and persisted dictionary reviews."""

from dataclasses import dataclass
from itertools import product
import json
import sqlite3

from .conversion import Choice, DslError, parse_dsl


@dataclass(frozen=True)
class ReviewedVariant:
    zamanalif: str
    policies: tuple[tuple[tuple[str, str], ...], ...]


@dataclass(frozen=True)
class AnnotationVariant:
    zamanalif: str
    policies: tuple[tuple[tuple[str, str], ...], ...]


def annotation_display_variants(
    zamanalif_dsl: str,
    *,
    limit: int = 3,
) -> tuple[str, ...]:
    """Resolve a DSL suggestion into a preferred plain word and alternatives."""
    if not zamanalif_dsl or limit < 1:
        return ()
    result = parse_dsl(zamanalif_dsl)
    preferred = result.resolve()
    variants = [preferred]
    choices: dict[str, tuple[str, ...]] = {}
    for segment in result.segments:
        if isinstance(segment, Choice) and segment.rule_id not in choices:
            choices[segment.rule_id] = tuple(option for option, _ in segment.options)
    for selected in product(*(choices.values())):
        policy = dict(zip(choices, selected, strict=True))
        try:
            candidate = result.resolve(policy)
        except DslError:
            continue
        if candidate not in variants:
            variants.append(candidate)
        if len(variants) >= limit:
            break
    return tuple(variants)


def annotation_variants(
    zamanalif_dsl: str,
    *,
    default_policy: dict[str, str] | None = None,
) -> tuple[AnnotationVariant, ...]:
    """Return every distinct plain rendering and the policies that select it."""
    if not zamanalif_dsl:
        return ()
    result = parse_dsl(zamanalif_dsl)
    choices: dict[str, tuple[str, ...]] = {}
    for segment in result.segments:
        if isinstance(segment, Choice) and segment.rule_id not in choices:
            choices[segment.rule_id] = tuple(option for option, _ in segment.options)
    if not choices:
        return (AnnotationVariant(result.resolve(), ((),)),)

    grouped: dict[str, list[tuple[tuple[str, str], ...]]] = {}
    order: list[str] = []
    preferred = result.resolve(default_policy)
    order.append(preferred)
    grouped[preferred] = []
    for selected in product(*(choices.values())):
        policy = tuple(zip(choices, selected, strict=True))
        try:
            rendered = result.resolve({**(default_policy or {}), **dict(policy)})
        except DslError:
            continue
        if rendered not in grouped:
            grouped[rendered] = []
            order.append(rendered)
        grouped[rendered].append(policy)
    return tuple(
        AnnotationVariant(zamanalif=value, policies=tuple(grouped[value]))
        for value in order
    )


def load_stored_variants(
    conn: sqlite3.Connection,
) -> dict[str, tuple[ReviewedVariant, ...]]:
    grouped: dict[str, list[ReviewedVariant]] = {}
    for word, _, zamanalif, policies_json in conn.execute(
        """
        select normalized_word, position, zamanalif, policies_json
        from reviewed_word_variants
        order by normalized_word, position
        """
    ):
        raw_policies = json.loads(policies_json)
        policies = tuple(
            tuple((str(rule), str(option)) for rule, option in policy.items())
            for policy in raw_policies
        )
        grouped.setdefault(str(word), []).append(
            ReviewedVariant(str(zamanalif), policies)
        )
    return {word: tuple(variants) for word, variants in grouped.items()}


def replace_stored_variants(
    conn: sqlite3.Connection,
    word: str,
    variants: tuple[ReviewedVariant, ...],
    now: str,
) -> None:
    conn.execute(
        "delete from reviewed_word_variants where normalized_word = ?",
        (word,),
    )
    conn.executemany(
        """
        insert into reviewed_word_variants(
            normalized_word, position, zamanalif, policies_json, updated_at
        ) values (?, ?, ?, ?, ?)
        """,
        [
            (
                word,
                position,
                variant.zamanalif,
                json.dumps(
                    [dict(policy) for policy in variant.policies],
                    ensure_ascii=False,
                    separators=(",", ":"),
                ),
                now,
            )
            for position, variant in enumerate(variants)
        ],
    )

"""Locate annotation tokens in the original sentence, in source order."""

from collections.abc import Iterable


class TokenAlignmentError(ValueError):
    """A token is malformed or missing from the rest of the sentence."""


def find_token_span(sentence: str, text: str, cursor: int) -> tuple[int, int] | None:
    start = sentence.find(text, cursor)
    if start < 0:
        return None
    return start, start + len(text)


def token_spans(sentence: str, tokens: Iterable[object]) -> list[tuple[int, int]]:
    spans = []
    cursor = 0
    for index, token in enumerate(tokens):
        if not isinstance(token, dict):
            raise TokenAlignmentError(f"token {index} must be an object")
        text = token.get("text")
        if not isinstance(text, str) or not text:
            raise TokenAlignmentError(f"token {index} has invalid text")
        span = find_token_span(sentence, text, cursor)
        if span is None:
            raise TokenAlignmentError(f"token {index} is missing or out of order: {text!r}")
        spans.append(span)
        cursor = span[1]
    return spans

"""Short mode only. Offsets refer to raw Monocorpus Markdown."""

from collections import defaultdict
import re
import unicodedata

from .segment import ABBREVIATIONS, SentenceRecord

BUCKETS = ((1, 3), (4, 6), (7, 10), (11, 15), (16, 20))
WORD = re.compile(r"[а-яёәөүҗңһ]+(?:[-‐‑][а-яёәөүҗңһ]+)*", re.I)
END = re.compile(r"""[.!?…]+["'»”’)}\]]*|\n+""")
ABBR = re.compile(
    r"(?<!\w)(?:"
    + "|".join(
        re.escape(x).replace(r"\ ", r"\s*") for x in ABBREVIATIONS - {"ул.", "ел."}
    )
    + r"|[а-яёәөүҗңһa-z]\.)$",
    re.I,
)
ADDRESS = re.compile(
    r"(?:\d{6}|адрес|урамы|район|город|факс|тел\.|почта|,\s*\d+\b)", re.I
)
CONTACT = re.compile(
    r"@|https?://|www\.|(?:\d[ ()+–-]*){7}|\b(?:тел|факс|адрес)\s*[:.]", re.I
)
MARKUP = re.compile(r"^\s*(?:[#>*|=]|[-+]\s|\d+[.)]\s)|[|<>\x60]|\!\[|\]\(|\*\*|\[\^")
TATAR = re.compile("[әөүҗңһ]", re.I)


def words(text):
    return [w.casefold() for w in WORD.findall(unicodedata.normalize("NFC", text))]


def key(text):
    return (
        " ".join(unicodedata.normalize("NFC", text).casefold().split())
        .rstrip(".!?…")
        .strip()
    )


def bucket(n, buckets=BUCKETS):
    return next((i for i, (a, b) in enumerate(buckets) if a <= n <= b), None)


def spans(text):
    start = 0
    previous_join = False
    for m in END.finditer(text):
        end = m.end()
        joined = False
        if not m[0].startswith("\n"):
            after = text[end : end + 64]
            nxt = after.lstrip()
            if m[0] == ".":
                prefix = text[max(0, end - 40) : end]
                if ABBR.search(prefix):
                    continue
                if re.search(r"\bул\.$", prefix, re.I) and ADDRESS.search(
                    prefix + after
                ):
                    continue
                if prefix[-2:-1].isdigit() and after[:1].isdigit():
                    continue
            if nxt[:1].islower() and "\n" not in after[: len(after) - len(nxt)]:
                continue
            if after and not after[0].isspace():
                if not (
                    after[0].isupper()
                    and WORD.match(after)
                    and WORD.search(text[max(start, m.start() - 3) : m.start()])
                ):
                    continue
                joined = True
        raw = text[start:end]
        if raw.strip():
            yield (
                SentenceRecord(
                    raw.strip(),
                    start + len(raw) - len(raw.lstrip()),
                    start + len(raw.rstrip()),
                ),
                (["missing_space"] if joined or previous_join else []),
            )
        start = end
        previous_join = joined
    if text[start:].strip():
        yield (
            SentenceRecord(
                text[start:].strip(),
                start + len(text[start:]) - len(text[start:].lstrip()),
                len(text.rstrip()),
            ),
            (["missing_space"] if previous_join else []),
        )


def reject(text, tokens, known, tatar_doc):
    if MARKUP.search(text) or CONTACT.search(text):
        return "markup_or_contact"
    if (
        text.isupper()
        or re.search(r"(.)\1{4}|\ufffd|\xad|[A-Za-z][А-Яа-я]|[А-Яа-я][A-Za-z]", text)
        or text.endswith(("-", ",", ":", ";", "—"))
        or max(map(len, tokens)) > 40
        or sum(map(len, tokens)) < 0.8 * sum(ch.isalpha() for ch in text)
    ):
        return "artifact"
    if not TATAR.search(text) and not (tatar_doc and all(w in known for w in tokens)):
        return "language"
    if not re.search(r'[.!?…][»”")]*$', text):
        if not tatar_doc or not all(w in known for w in tokens) or len(tokens) > 10:
            return "fragment"
    return None


def close(a, b, limit):
    """Levenshtein distance within the diagonal band of feasible edits."""
    if abs(len(a) - len(b)) > limit:
        return False
    prev = dict(enumerate(range(limit + 1)))
    for i, char in enumerate(a, 1):
        curr = {0: i}
        for j in range(max(1, i - limit), min(len(b), i + limit) + 1):
            curr[j] = min(
                prev.get(j, limit) + 1,
                curr.get(j - 1, limit) + 1,
                prev[j - 1] + (char != b[j - 1]),
            )
        if min(curr.values()) > limit:
            return False
        prev = curr
    return prev[len(b)] <= limit


class Duplicates:
    def __init__(self, threshold, max_words=20):
        self.max_words = max_words
        self.threshold = threshold
        self.exact = set()
        self.grams = []
        self.postings = defaultdict(list)

    def add(self, text, *, baseline=False):
        k = key(text)
        if k in self.exact:
            return False
        ws = words(text)
        if len(ws) >= 7:
            grams = set(zip(ws, ws[1:], ws[2:]))
            # Even a perfect maximum-length subset cannot match a long passage.
            if baseline and len(grams) * self.threshold > self.max_words - 2:
                self.exact.add(k)
                return True
            if not baseline:
                for i in {i for g in grams for i in self.postings.get(g, ())}:
                    other = self.grams[i]
                    if len(grams & other) >= self.threshold * len(grams | other):
                        return False
            for g in grams:
                self.postings[g].append(len(self.grams))
            self.grams.append(grams)
        self.exact.add(k)
        return True


# Applied after preparation so older candidate databases can be reused.
INVALID = re.compile(
    r"[^а-яА-ЯёЁәӘөӨүҮҗҖңҢһҺ0-9\s.,!?«»()–—‐‑:;\-]|[.!?].|[,;:]\S|\d{4,}|\w[-‐‑]\s|\s[-‐‑]\w"
)
PLAIN = re.compile(r"[а-яёәөүҗңһ ]+", re.I)
RUSSIAN = frozenset(
    "в во с со из на не по для что это как при от или его она они он был была были уже который чтобы под до за мы но только будет если".split()
)
STYLES = ("plain", "statement", "bare", "question", "exclamation", "dialogue")


BARE_RESPONSES = frozenset(
    "әйе юк рәхмәт сәлам исәнмесез ярый була кирәк түгел әйбәт яхшы мөмкин бар".split()
)
BARE_ENDINGS = (
    "ам",
    "әм",
    "ыйм",
    "им",
    "сың",
    "сең",
    "абыз",
    "әбез",
    "ыйбыз",
    "ибез",
    "дым",
    "дем",
    "тым",
    "тем",
    "ганмын",
    "гәнмен",
)


def sentence_style(s, ws, known, genre=None, *, prose=False):
    """Return a single style, or None for likely noise or fragments."""
    if genre and re.search(
        r"\b(dictionary|glossary|poetry|bibliography)\b", genre, re.I
    ):
        return None
    if prose:
        # Repeated labels from a table can survive Markdown removal intact.
        if len(ws) >= 6 and len(set(ws)) <= len(ws) // 3:
            return None
        # Keep natural enumerations and quoted dialogue in continuous prose.
        if re.search(r"[,;:]{2}|[!?]{4}|\d+[.)]\s+\w+.*\d+[.)]\s+", s):
            return None
        check = re.sub(r"[.!?]([»”])$", r"\1", s)
        if INVALID.search(check):
            return None
    elif INVALID.search(s) or s.count(",") >= 4 or ";" in s or ":" in s:
        return None
    for left, right in (("«", "»"), ("(", ")")):
        if left in s or right in s:
            if (
                s.count(left) != 1
                or s.count(right) != 1
                or s.index(left) > s.index(right)
            ):
                return None
    first = s.lstrip("—– «")
    if not first or not (first[0].isupper() or first[0].isdigit()):
        return None
    if (s.rstrip("»”") if prose else s)[-1:] not in ".!?":
        # Unpunctuated lines are often chapter titles or broken verse.
        if not PLAIN.fullmatch(s) or not (
            ws[-1] in BARE_RESPONSES
            or (
                len(ws) > 1
                and ws[-1] not in {"һәм", "исем"}
                and ws[-1].endswith(BARE_ENDINGS)
            )
        ):
            return None
        return "bare"
    if ws[-1] in {"һәм", "ләкин", "әмма", "чөнки", "яки"}:
        return None
    if len(set(ws) & RUSSIAN) >= 2:
        return None
    # A single Tatar loan or name in a foreign passage is weak evidence.
    if sum(w in known or bool(TATAR.search(w)) for w in ws) * 3 < len(ws) * 2:
        return None
    if s.startswith(("—", "–", "«")):
        return "dialogue"
    if s.endswith("?"):
        return "question"
    if s.endswith("!"):
        return "exclamation"
    return "plain" if PLAIN.fullmatch(s[:-1]) else "statement"

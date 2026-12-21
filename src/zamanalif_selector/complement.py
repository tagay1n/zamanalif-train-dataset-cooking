"""Selection-only signals for the error-focused Monocorpus extension."""

from collections import Counter, defaultdict
import re
import unicodedata

from tatar_preannotator.word_export import conversion_branches

from .short_text import Duplicates, WORD, close, spans


def compact(text):
    return "".join(
        c for c in unicodedata.normalize("NFC", text).casefold() if c.isalnum()
    )


def template(text):
    tokens = re.findall(r"\w+", text)
    if len(tokens) < 6:
        return None
    return tuple(
        "#" if t.isdecimal() else "@" if i and t.istitle() else t.casefold()
        for i, t in enumerate(tokens)
    )


class ComplementDuplicates(Duplicates):
    """Index whole sentences, embedded boundaries and small character edits."""

    def __init__(self, config):
        super().__init__(config["similarity"], config["buckets"][-1][1])
        self.normalized = set()
        self.templates = set()
        self.anchors = defaultdict(list)

    def add(self, text, *, baseline=False):
        normalized = compact(text)
        shape = template(text)
        if not baseline:
            if normalized in self.normalized or shape in self.templates:
                return False
            if self.near(normalized):
                return False
        if not super().add(text, baseline=baseline):
            return False
        self.normalized.add(normalized)
        if shape:
            self.templates.add(shape)
        if baseline:
            for span, _ in spans(text):
                self.normalized.add(compact(span.sentence))
        # With d edits at least one of d+1 disjoint anchors survives.
        length = len(normalized)
        limit = min(6, length * 6 // 63)
        width = min(9, length // (limit + 1))
        if limit:
            for i in range(limit + 1):
                pos = i * (length - width) // limit
                self.anchors[normalized[pos : pos + width]].append((pos, normalized))
        return True

    def near(self, text):
        limit = min(6, len(text) * 6 // 63)
        seen = set()
        if not limit:
            return False
        for width in (5, 6, 7, 8, 9) if len(text) <= 36 else (9,):
            for i in range(len(text) - width + 1):
                for pos, old in self.anchors.get(text[i : i + width], ()):
                    if old in seen or abs(i - pos) > limit:
                        continue
                    seen.add(old)
                    if close(old, text, min(limit, len(old) * 6 // 63)):
                        return True
        return False


def annotation_cost(ev, ws):
    counts = Counter()
    unresolved = set()
    for word in ws:
        if word in ev.contextual:
            kind = "contextual"
        elif word in ev.reviewed:
            kind = "reviewed"
        elif conversion_branches(word).state == "origin_independent":
            kind = "deterministic"
        elif word in ev.family:
            kind = "family"
        else:
            kind = "unresolved"
            unresolved.add(word)
        counts[kind] += 1
    return dict(counts), sorted(unresolved)


def focus_signals(ev, text, ws, targets):
    """Return one strongest signal per topic, with lexical evidence for review."""
    signals = {}
    stems = ev.config["stems"]

    def offer(topic, word, weight):
        if topic not in signals or weight > signals[topic][1]:
            signals[topic] = (word, weight)

    for t in targets:
        if t["predicted_reading"]:
            offer("context", t["word"], 16)
    for i, match in enumerate(WORD.finditer(unicodedata.normalize("NFC", text))):
        word = ws[i]
        for topic, prefixes in stems.items():
            if word.startswith(prefixes):
                offer(topic, word, 12)
        if word in ev.contextual and len(ev.forms.get(word, {})) > 1:
            offer("context", word, 7)
        if i and match[0][0].isupper() and any(c in word for c in "кгв"):
            offer("names", word, 6)
        readings = ev.forms.get(word, {})
        if "ё" in word or ("е" in word and any("yo" in r for r in readings)):
            offer("vowels", word, 7)
        if any("ʼ" in r for r in readings):
            offer("apostrophes", word, 7)
        if "ц" in word or word.endswith(("ия", "овка", "истка", "евка")):
            offer("loans", word, 6)
    repeated = Counter(zip(ws, ws[1:]))
    if repeated and max(repeated.values()) >= 2:
        offer("repetition", " ".join(repeated.most_common(1)[0][0]), 14)
    elif text.count(",") >= 3 and len(ws) >= 8:
        offer("repetition", "enumeration", 4)
    elif any(a == b for a, b in zip(ws, ws[1:])):
        offer("repetition", "repeated word", 5)
    return signals


def targeted_scores(ev, ws, signals, cost, unknown):
    if not signals:
        return None, {}
    topic = max(signals, key=lambda k: signals[k][1])
    word, weight = signals[topic]
    family = ev.family.get(word, word)
    value = weight / (1 + 2 * len(unknown) + 0.3 * cost.get("family", 0))
    if word in ev.reviewed:
        value *= 1.25
    value *= 1 + ev.factor(ev.count[word])
    scores = {word: value, "family:" + family: value / 2}
    if word in ws:
        i = ws.index(word)
        window = " ".join(ws[max(0, i - 2) : i + 3])
        scores["context:" + window] = value / 3
    return topic, scores


def apportion(total, weights):
    """Largest remainders with stable tie breaking."""
    denominator = sum(weights.values())
    if not denominator:
        return dict.fromkeys(weights, 0)
    result = {k: total * w // denominator for k, w in weights.items()}
    order = sorted(weights, key=lambda k: -(total * weights[k] % denominator))
    for k in order[: total - sum(result.values())]:
        result[k] += 1
    return result


def demands(config, quotas, reserve):
    if not reserve:
        return quotas
    ratio = config["reserve_ratio"]
    if "focus" in config:
        return apportion(round(sum(quotas.values()) * ratio), quotas)
    return {k: round(n * ratio) for k, n in quotas.items()}


def validate(config):
    buckets = config["buckets"]
    if (
        not buckets
        or buckets[0][0] != 1
        or any(
            low > high or (i and low != buckets[i - 1][1] + 1)
            for i, (low, high) in enumerate(buckets)
        )
    ):
        raise SystemExit("Expected consecutive length buckets starting at one")
    topics = {"names", "context", "loans", "vowels", "apostrophes", "repetition"}
    if (
        set(config["focus"]) != topics
        or set(config["stems"]) != topics - {"repetition"}
        or any(type(n) is not int or n <= 0 for n in config["focus"].values())
        or len(config["targeted"]) != len(config["quotas"])
        or any(
            type(n) is not int or not 0 <= n <= q
            for n, q in zip(config["targeted"], config["quotas"])
        )
        or sum(config["focus"].values()) != sum(config["targeted"])
        or config["drop_period_ratio"] != 0
        or not 0 <= config["reserve_ratio"] <= 1
    ):
        raise SystemExit("Invalid complement targets, focus weights or ratios")
    config["buckets"] = [tuple(b) for b in buckets]
    config["stems"] = {k: tuple(v) for k, v in config["stems"].items()}

"""Measure evidence only on released examples, resolving the actual approved spellings."""

from collections import Counter, defaultdict
from functools import lru_cache
import json
import math
import re

from tatar_preannotator.corpus_index import CorpusResolver, records, fold
from tatar_preannotator.conversion import resolve_dsl
from tatar_preannotator.word_export import conversion_branches, normalize_word
from .features import CONDITIONAL_LETTERS, vowel_harmony_class


@lru_cache(maxsize=200000)
def patterns(w):
    padded = "^" + w + "$"
    return sorted(
        {padded[i : i + 3] for i, c in enumerate(w) if c in CONDITIONAL_LETTERS}
    )


def neighbors(ws, i):
    return set(ws[max(0, i - 3) : i] + ws[i + 1 : i + 4]) - {""}


class Evidence:
    def __init__(self, config):
        self.config = config
        self.thresholds = sorted(config["evidence"].items())
        self.count = Counter()
        self.docs = defaultdict(set)
        self.document_counts = {}
        self.forms = defaultdict(Counter)
        self.cues = defaultdict(lambda: defaultdict(Counter))
        self.exceptions = set()
        self.family = {}
        self.family_count = Counter()
        self.pattern_count = Counter()
        self.reviewed = set()
        self.contextual = set()

    def load(self, db, path, ids, policy, progress=None):
        resolver = CorpusResolver(path, db, policy)
        self.reviewed = set(resolver.words)
        self.contextual = {
            w for w, d in resolver.resolutions.items() if d == "contextual_homonym"
        }
        self.family = dict(
            db.execute("select normalized_word,lemma from reviewed_word_derivations")
        )
        for lemma in list(self.family.values()):
            self.family.setdefault(lemma, lemma)
        sources = dict(db.execute("select id,source_id from samples"))
        seen = set()
        rows = records(db, ids)
        if progress:
            rows = progress.track(
                rows, "Index evidence", len(ids), lambda: f"{len(self.count):,} forms"
            )
        for sid, text, raw in rows:
            seen.add(sid)
            tokens = json.loads(raw)
            ws = [normalize_word(x["text"]) for x in tokens]
            pairs = set()
            for i, (_, _, result) in enumerate(resolver.sentence(sid, text, tokens)):
                w = ws[i]
                if not w or not result.text:
                    continue
                latin = fold("zamanalif", result.text.strip('.,!?«»()"'))
                pairs.add((w, latin))
                if result.source == "contextual" or w in self.contextual:
                    self.contextual.add(w)
                    self.cues[w][latin].update(neighbors(ws, i))
                if result.source in ("dictionary", "contextual"):
                    suggestion = conversion_branches(w).suggestion(result.origin)
                    if suggestion and latin != fold(
                        "zamanalif", resolve_dsl(suggestion, policy)
                    ):
                        self.exceptions.add(w)
            distinct = {w for w, _ in pairs}
            self.count.update(distinct)
            self.family_count.update(
                {self.family[w] for w in distinct if w in self.family}
            )
            self.pattern_count.update({p for w in distinct for p in patterns(w)})
            for w, latin in pairs:
                self.forms[w][latin] += 1
                self.docs[w].add(sources[sid])
        if seen != ids:
            raise ValueError("Baseline export IDs do not match annotated samples")

    def save(self, db):
        db.execute(
            "create table evidence(word primary key, sentences, documents, readings, exception, family, cues)"
        )
        db.executemany(
            "insert into evidence values(?,?,?,?,?,?,?)",
            (
                (
                    w,
                    n,
                    len(self.docs[w]),
                    json.dumps(self.forms[w], ensure_ascii=False),
                    w in self.exceptions,
                    self.family.get(w),
                    json.dumps(self.cues.get(w, {}), ensure_ascii=False),
                )
                for w, n in self.count.items()
            ),
        )
        db.execute("create table patterns(pattern primary key, sentences)")
        db.executemany("insert into patterns values(?,?)", self.pattern_count.items())

        db.execute("create table state(data)")
        db.execute(
            "insert into state values(?)",
            (
                json.dumps(
                    dict(
                        family=self.family,
                        family_count=self.family_count,
                        reviewed=sorted(self.reviewed),
                        contextual=sorted(self.contextual),
                    ),
                    ensure_ascii=False,
                ),
            ),
        )

    def restore(self, db):
        state = json.loads(db.execute("select data from state").fetchone()[0])
        self.family = state["family"]
        self.family_count.update(state["family_count"])
        self.reviewed.update(state["reviewed"])
        self.contextual.update(state["contextual"])
        self.pattern_count.update(
            dict(db.execute("select pattern,sentences from patterns"))
        )
        for w, n, docs, forms, exception, cues in db.execute(
            "select word,sentences,documents,readings,exception,cues from evidence"
        ):
            self.count[w] = n
            self.document_counts[w] = docs
            self.forms[w].update(json.loads(forms))
            if exception:
                self.exceptions.add(w)
            if cues != "{}":
                for reading, counts in json.loads(cues).items():
                    self.cues[w][reading].update(counts)

    def factor(self, n):
        return next(v for limit, v in self.thresholds if n <= limit)

    @lru_cache(maxsize=2048)
    def unique_cues(self, w):
        # A neighbor seen for multiple readings cannot distinguish them.
        counts = Counter(x for cues in self.cues[w].values() for x in cues)
        return [
            (reading, {x for x in cues if counts[x] == 1})
            for reading, cues in sorted(self.cues[w].items())
        ]

    def targets(self, ws, supported):
        weights = self.config["weights"]
        for w in dict.fromkeys(ws):
            n = self.count[w]
            family = self.family.get(w)
            if not (n or family or w in supported):
                continue
            reasons = {"deterministic": weights["deterministic"] * self.factor(n)}
            prediction = None
            if w in self.contextual and len(self.forms.get(w, {})) > 1:
                context = set().union(
                    *(neighbors(ws, i) for i, x in enumerate(ws) if x == w)
                )
                for reading, cues in self.unique_cues(w):
                    if context & cues:
                        value = weights["context"] * self.factor(self.forms[w][reading])
                        if value > reasons.get("context", 0):
                            prediction = reading
                            reasons["context"] = value
            if w in self.exceptions:
                reasons["exception"] = weights["exception"] * self.factor(n)
            if conversion_branches(w).state == "origin_dependent":
                reasons["branches"] = weights["branches"] * self.factor(n)
            if vowel_harmony_class(w) == "mixed_front_back":
                reasons["mixed"] = weights["mixed"] * self.factor(n)
            if re.search("[цъьёщ]", w):
                reasons["borrowed"] = weights["borrowed"] * self.factor(n)
            if family and self.family_count[family] <= 10:
                reasons["family"] = weights["family"] * self.factor(
                    self.family_count[family]
                )
            rare = {
                p: weights["pattern"] * self.factor(self.pattern_count[p])
                for p in patterns(w)
                if self.pattern_count[p] <= 10
            }
            # Corpus support alone is weaker than an approved spelling.
            if not n and w not in self.reviewed:
                reasons = {k: v * 0.2 for k, v in reasons.items()}
                rare = {k: v * 0.2 for k, v in rare.items()}
            elif w in self.reviewed and n <= 5:
                reasons = {k: v * 1.5 for k, v in reasons.items()}
            yield dict(
                word=w,
                existing_sentences=n,
                documents=self.document_counts.get(w, len(self.docs.get(w, ()))),
                family=family,
                reasons=reasons,
                patterns=rare,
                predicted_reading=prediction,
                readings=dict(self.forms.get(w, {})),
                reviewed=w in self.reviewed,
            )


def features(targets):
    gains = {}
    for t in targets:
        reasons = t["reasons"]
        gains[t["word"]] = max(
            v for k, v in reasons.items() if k not in ("context", "family")
        )
        if t["predicted_reading"]:
            gains["reading:" + t["word"] + "=" + t["predicted_reading"]] = reasons[
                "context"
            ]
        if "family" in reasons:
            gains["family:" + t["family"]] = reasons["family"]
        gains.update({"pattern:" + p: v for p, v in t["patterns"].items()})
    return gains


FORMAL = (
    "муниципаль",
    "нигезләмә",
    "федераль",
    "административ",
    "юридик",
    "министрлык",
    "республикасы",
    "комиссия",
    "карары",
    "предприятие",
)


def everyday(text, ws, counts):
    frequency = sum(min(1, math.log1p(counts[w]) / 5) for w in ws) / len(ws)
    conversational = any(
        w
        in {
            "мин",
            "син",
            "сез",
            "без",
            "әйе",
            "юк",
            "рәхмәт",
            "сәлам",
            "исәнмесез",
            "хәерле",
            "ничек",
            "кайда",
            "нәрсә",
            "зинһар",
        }
        or w.endswith(("сың", "сез", "быз", "без", "гыз", "гез", "әм", "ам"))
        for w in ws
    )
    formal = any(w.startswith(FORMAL) for w in ws)
    return (1 + frequency + conversational) * (0.25 if formal else 1)

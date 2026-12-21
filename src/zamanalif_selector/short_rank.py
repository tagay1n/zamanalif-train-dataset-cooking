"""Disk-backed preparation and lazy greedy selection for short sentences."""

from collections import Counter, defaultdict
import hashlib
import heapq
import json
import math
import re
from . import complement
from . import short_checkpoint as checkpoint
from .short_progress import ShortProgress
from .short_text import (
    spans,
    words,
    key,
    bucket,
    reject,
    TATAR,
    BUCKETS,
    STYLES,
    sentence_style,
)
from .short_evidence import features, everyday


FILTER_INTERVAL = 100
SCORE_INTERVAL = 250_000


def filter_state(db):
    db.execute(
        "create table if not exists filter_state(id integer primary key, stats, complete)"
    )
    row = db.execute("select stats, complete from filter_state where id=1").fetchone()
    return (Counter(json.loads(row[0])), bool(row[1])) if row else (Counter(), False)


def prepare(db, documents, ev, duplicates, stats):
    def commit(complete):
        # The cursor, counters, unseen words and candidates advance together.
        db.execute(
            "insert or replace into filter_state values(1,?,?)",
            (json.dumps(stats), complete),
        )
        db.commit()

    buckets = ev.config.get("buckets", BUCKETS)
    filter_state(db)
    db.executescript("""
        create table if not exists candidates(k text unique, source, genre, year, start, end, sentence, flags);
        create table if not exists unseen(word text primary key, source text) without rowid;
    """)
    for doc in documents:
        stats["documents"] += 1
        if not doc.get("id"):
            raise ValueError("Missing Monocorpus document ID")
        source = str(doc["id"])
        text = doc["text"] or ""
        sample = text[:10000]
        tatar = len(TATAR.findall(sample)) >= max(2, len(sample) * 0.02)
        unknown = set()
        for span, flags in spans(text):
            s = span.sentence
            ws = words(s)
            reason = (
                "length"
                if bucket(len(ws), buckets) is None
                else reject(s, ws, ev.count, tatar)
            )
            if "focus" in ev.config and not reason:
                if flags or "\n" in s or re.search(r"\d(?:[ -]?\d){6}", s):
                    reason = "broken_layout_or_contact"
                elif complement.compact(s) in duplicates.normalized:
                    reason = "embedded_or_normalized"
            if reason:
                stats[reason] += 1
                continue
            k = key(s)
            if k in duplicates.exact:
                stats["baseline_duplicate"] += 1
                continue
            unknown.update(w for w in ws if not ev.count[w])
            if not TATAR.search(s):
                flags.append("language")
            if s[-1].isalpha():
                flags.append("unpunctuated")
            inserted = db.execute(
                "insert or ignore into candidates values(?,?,?,?,?,?,?,?)",
                (
                    k,
                    source,
                    doc.get("genre"),
                    doc.get("publish_year"),
                    span.start_char,
                    span.end_char,
                    s,
                    json.dumps(flags),
                ),
            ).rowcount
            stats["eligible" if inserted else "duplicate"] += 1
        # NULL records support from at least two distinct documents.
        db.executemany(
            """insert into unseen values(?,?) on conflict(word) do update
                         set source=null where source!=excluded.source""",
            ((w, source) for w in sorted(unknown)),
        )
        if stats["documents"] % FILTER_INTERVAL == 0:
            commit(False)
    commit(True)


def quotas(config):
    result = {}
    for i, n in enumerate(config["quotas"]):
        hard = (
            config["targeted"][i]
            if "focus" in config
            else round(n * config["difficult_ratio"])
        )
        result[i, "difficult"] = hard
        result[i, "everyday"] = n - hard
    return result


def style_slots(n, config):
    # Largest remainders preserve exact group totals even for tiny runs.
    weights = config["styles"]
    slots = {k: n * weights[k] // 100 for k in STYLES}
    order = sorted(STYLES, key=lambda k: -(n * weights[k] % 100))
    for k in order[: n - sum(slots.values())]:
        slots[k] += 1
    return slots


def details(ev, s, supported, ws=None):
    if ws is None:
        ws = words(s)
    targets = list(ev.targets(ws, supported))
    hard = [t for t in targets if len(t["reasons"]) > 1 or t["patterns"]]
    return ws, targets, features(hard)


def shortlist(db, ev, config, progress, stats, cache=None):
    rejected = 0
    supported = {
        w for (w,) in db.execute("select word from unseen where source is null")
    }
    pools = defaultdict(list)
    sizes = quotas(config)
    focus = config.get("focus")
    buckets = config.get("buckets", BUCKETS)
    if focus:
        for i in range(len(buckets)):
            total = sizes.pop((i, "difficult"))
            for topic, amount in complement.apportion(total, focus).items():
                sizes[i, topic] = max(1, amount) if total else 0
    limits = {
        (i, c, style): max(min(n, 10), count) * config["shortlist_factor"]
        for (i, c), n in sizes.items()
        for style, count in style_slots(n, config).items()
    }
    random_pool = defaultdict(list)
    total = db.execute("select count(*) from candidates").fetchone()[0]
    start = 0
    scoring = checkpoint.signature(
        {
            k: config[k]
            for k in (
                "ranking_version",
                "styles",
                "weights",
                "evidence",
                "seed",
                "shortlist_factor",
                "difficult_ratio",
                "quotas",
            )
            if k in config
        }
    )
    if focus:
        scoring = checkpoint.signature(config)
    if cache and cache.exists():
        saved = checkpoint.load(cache)
        if saved["scoring"] == scoring and saved["total"] == total:
            start = saved["cursor"]
            rejected = saved["rejected"]
            for i, category, style, items in saved["pools"]:
                pools[i, category, style] = [tuple(item) for item in items]
            for i, items in saved["random"]:
                random_pool[i] = [tuple(item) for item in items]
            progress.log(f"Restored scores through candidate {start:,} of {total:,}")
        del saved

    def save_scores(cursor):
        if cache:
            checkpoint.save(
                cache,
                dict(
                    cursor=cursor,
                    total=total,
                    scoring=scoring,
                    rejected=rejected,
                    pools=[
                        [i, c, style, items] for (i, c, style), items in pools.items()
                    ],
                    random=list(random_pool.items()),
                ),
            )

    # Candidate rowids are contiguous: INSERT OR IGNORE without AUTOINCREMENT or deletes.
    progress.log(f"Scoring checkpoint interval · {SCORE_INTERVAL:,} candidates")
    rows = db.execute(
        "select rowid,k,source,sentence,genre from candidates where rowid>? order by rowid",
        (start,),
    )
    for rid, k, source, s, genre in progress.track(
        rows, "Score candidates", total - start, lambda: f"{rejected:,} rejected"
    ):
        ws = words(s)
        style = sentence_style(s, ws, ev.count, genre, prose=bool(focus))
        if not style:
            rejected += 1
            if rid % SCORE_INTERVAL == 0:
                save_scores(rid)
            continue
        i = bucket(len(ws), buckets)
        targeted = "difficult"
        if focus:
            targets = (
                list(ev.targets(ws, supported))
                if not ev.contextual.isdisjoint(ws)
                else ()
            )
            signals = complement.focus_signals(ev, s, ws, targets)
            cost, unknown = complement.annotation_cost(ev, ws)
            targeted, gains = complement.targeted_scores(ev, ws, signals, cost, unknown)
            if targeted == "context":
                for target in targets:
                    if (
                        target["predicted_reading"]
                        and target["word"] == signals["context"][0]
                    ):
                        reading = target["predicted_reading"]
                        word = target["word"]
                        gains[f"reading:{word}={reading}"] = gains[word] * ev.factor(
                            ev.forms[word][reading]
                        )
                        break
        else:
            _, targets, gains = details(ev, s, supported, ws)
        tie = int.from_bytes(
            hashlib.sha256(f"{config['seed']}:{k}".encode()).digest()[:8], "big"
        )
        randoms = random_pool[i]
        heapq.heappush(randoms, (tie, rid))
        if len(randoms) > config["quotas"][i]:
            heapq.heappop(randoms)
        for category in (targeted, "everyday"):
            if not category:
                continue
            if focus and category != "everyday":
                scores = gains
            elif category == "difficult":
                if not gains:
                    continue
                # Limit the total reward for stacking novel trigrams.
                pattern_total = sum(
                    v for k, v in gains.items() if k.startswith("pattern:")
                )
                scale = 1 / (
                    math.sqrt(len(ws))
                    * (1 + sum(w not in ev.count and w not in supported for w in ws))
                )
                scores = {
                    k: v
                    * scale
                    * (
                        4 / pattern_total
                        if k.startswith("pattern:") and pattern_total > 4
                        else 1
                    )
                    for k, v in gains.items()
                }
            else:
                value = everyday(s, ws, ev.count)
                if focus:
                    value /= 1 + 2 * len(unknown) + cost.get("contextual", 0)
                    if targeted:
                        value *= 0.5
                scores = {w: value / len(set(ws)) for w in sorted(set(ws))}
            pool = pools[i, category, style]
            heapq.heappush(pool, (sum(scores.values()), tie, rid, source, scores))
            if len(pool) > limits[i, category, style]:
                heapq.heappop(pool)
        if rid % SCORE_INTERVAL == 0:
            save_scores(rid)
    if start != total and total % SCORE_INTERVAL:
        save_scores(total)
    stats["quality_rejected"] = rejected
    progress.log(f"Quality screen excluded {rejected:,} candidates")
    progress.log("Measuring random sample coverage")
    random_features = set()
    for pool in progress.track(
        random_pool.values(), "Random comparison", len(random_pool)
    ):
        for _, rid in pool:
            s = db.execute(
                "select sentence from candidates where rowid=?", (rid,)
            ).fetchone()[0]
            random_features.update(details(ev, s, supported)[2])
    return supported, pools, random_features


def select(db, ev, config, duplicates, stats, progress=None, cache=None):
    progress = progress or ShortProgress(quiet=True)
    supported, pools, random_features = shortlist(
        db, ev, config, progress, stats, cache
    )
    for group, pool in pools.items():
        pools[group] = [(-score, tie, rid, src, g) for score, tie, rid, src, g in pool]
        heapq.heapify(pools[group])
    used = set()
    sequences = set()
    sources = Counter()
    covered = Counter()
    selected = []
    reserve = []
    demand = quotas(config)
    buckets = config.get("buckets", BUCKETS)
    focus = config.get("focus")
    for output in (selected, reserve):
        remaining = Counter()
        slots = complement.demands(config, demand, output is reserve)
        if focus:
            remaining.update(
                complement.apportion(
                    sum(n for (_, c), n in slots.items() if c == "difficult"), focus
                )
            )
        schedule = sorted(
            (j / n, group, style)
            for group, q in slots.items()
            for style, n in style_slots(q, config).items()
            for j in range(n)
        )
        label = "Selection slots" if output is selected else "Reserve slots"
        for _, group, requested in progress.track(
            schedule, label, len(schedule), lambda: f"{len(output):,} filled"
        ):
            i, category = group
            # Backfill scarce styles only inside the same length and category.
            topics = [category]
            if focus and category == "difficult":
                topics = sorted(focus, key=lambda t: -remaining[t] / focus[t])
            styles = dict.fromkeys((requested, *STYLES))
            for topic, style in ((t, st) for t in topics for st in styles):
                pool = pools[i, topic, style]
                while pool:
                    negative, tie, rid, src, scores = heapq.heappop(pool)
                    if rid in used:
                        continue
                    if sources[src] >= config["document_limit"]:
                        stats["document_cap_skips"] += 1
                        continue
                    score = sum(
                        v / math.sqrt(1 + covered[w]) for w, v in scores.items()
                    ) / (1 + 0.15 * sources[src])
                    if pool and score < -pool[0][0] - 1e-10:
                        heapq.heappush(pool, (-score, tie, rid, src, scores))
                        continue
                    genre, year, start, end, s, flags = db.execute(
                        "select genre,year,start,end,sentence,flags from candidates where rowid=?",
                        (rid,),
                    ).fetchone()
                    used.add(rid)
                    sequence = tuple(re.findall(r"\w+", s.casefold()))
                    if sequence in sequences or not duplicates.add(s):
                        stats["near_duplicate"] += 1
                        continue
                    sequences.add(sequence)
                    ws, targets, gains = details(ev, s, supported)
                    covered.update(set(ws) | set(gains))
                    sources[src] += 1
                    flags = json.loads(flags)
                    if any(t["predicted_reading"] for t in targets):
                        flags.append("contextual")
                    if any(not ev.count[w] and w in gains for w in ws):
                        flags.append("unseen_difficult")
                    if any(not ev.count[w] and w not in supported for w in ws):
                        flags.append("check_spelling")
                    metadata = {}
                    if focus:
                        signals = complement.focus_signals(ev, s, ws, targets)
                        cost, unknown = complement.annotation_cost(ev, ws)
                        metadata = dict(
                            primary=topic,
                            signals=signals,
                            annotation_counts=cost,
                            unresolved=unknown,
                        )
                        if unknown:
                            flags.append("needs_reading")
                        if cost.get("contextual") and "contextual" not in flags:
                            flags.append("contextual")
                        if category == "difficult":
                            remaining[topic] -= 1
                            covered.update(scores.keys() - set(ws) - set(gains))
                    output.append(
                        dict(
                            **metadata,
                            source_id=src,
                            genre=genre,
                            publish_year=year,
                            start=start,
                            end=end,
                            original=s,
                            sentence=s,
                            word_count=len(ws),
                            bucket="%d-%d" % buckets[i],
                            category=category,
                            style=style,
                            score=round(score, 6),
                            target_words=targets,
                            flags=flags,
                            terminal_period_removed=False,
                        )
                    )
                    break
                else:
                    continue
                break
        if not config["drop_period_ratio"]:
            continue
        for i, b in enumerate(buckets):
            rows = [r for r in output if r["bucket"] == "%d-%d" % b]
            limit = int(len(rows) * config["drop_period_ratio"])
            eligible = [
                r
                for r in rows
                if re.search(r"[а-яәөүҗңһё]{2,}\.$", r["sentence"])
                and not re.search(
                    r"\b(?:проф|акад|доц|рис|таб|стр|см|им|пр|елл)\.$",
                    r["sentence"],
                    re.I,
                )
            ]
            eligible.sort(
                key=lambda r: (
                    r["style"] != "plain",
                    hashlib.sha256(
                        f"{config['seed']}:{r['original']}".encode()
                    ).digest(),
                )
            )
            # Allocate removals proportionally, then fill any unused allowance.
            chosen = []
            for category in ("everyday", "difficult"):
                n = sum(r["category"] == category for r in rows)
                budget = int(n * config["drop_period_ratio"])
                chosen.extend(
                    [r for r in eligible if r["category"] == category][:budget]
                )
            originals = {r["original"] for r in chosen}
            chosen.extend(
                [r for r in eligible if r["original"] not in originals][
                    : limit - len(chosen)
                ]
            )
            for row in chosen:
                row["terminal_period_removed"] = True
                row["sentence"] = row["original"][:-1]
                row["flags"].append("period_removed")
    return selected, reserve, random_features

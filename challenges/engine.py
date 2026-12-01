"""Builds each day's study cards and exercises from the challenge content files.

Three kinds of challenge:
- "words": items are (expression, meaning, meaning in Bangla, example). The example marks the expression
  with *stars* so we can blank it out: "We *made a decision* quickly."
- "listen": a script read aloud (British voice), questions, a dictation sentence and key words.
- "grammar": a rule, examples and hand-written tasks.
All content is our own, written for FamilyEnglish.
"""

import random
import re

from .content import CHALLENGES, BY_SLUG  # noqa: F401

STAR = re.compile(r"\*(.+?)\*")
FREE_DAYS = 2


def clean(example):
    return STAR.sub(r"\1", example)


def gap(example):
    """('We ____ quickly.', 'made a decision') from 'We *made a decision* quickly.'"""
    m = STAR.search(example)
    if not m:
        return None, None
    return clean(example[:m.start()]) + "____" + clean(example[m.end():]), m.group(1)


def _choose(q, answer, wrong, why="", say="", rng=random):
    opts = [answer] + [w for w in wrong if w and w != answer][:3]
    rng.shuffle(opts)
    d = {"t": "choose", "q": q, "a": answer, "opts": opts, "why": why}
    if say:
        d["say"] = say
    return d


def exercises(ch, n, seed=None):
    """The exercises for day n (1-based) of challenge ch."""
    rng = random.Random(seed if seed is not None else f"{ch['slug']}-{n}")
    day = ch["days"][n - 1]
    kind = ch["kind"]
    out = []
    if kind == "words":
        items = day["items"]
        meanings = [it[1] for it in items]
        others = [it[1] for d in ch["days"] for it in d["items"] if it not in items]
        for expr, mean, mean_bn, ex in items:
            wrong = rng.sample([m for m in meanings if m != mean], k=min(2, len(meanings) - 1))
            wrong += rng.sample(others, k=1) if others else []
            out.append(_choose(f"What does “{expr}” mean?", mean, wrong, why=f"{expr} = {mean_bn}", rng=rng))
        for expr, mean, mean_bn, ex in items:
            g, ans = gap(ex)
            if g:
                out.append({"t": "type", "q": f"Complete: {g}", "a": ans, "why": clean(ex), "hint": mean_bn})
        for expr, mean, mean_bn, ex in rng.sample(items, k=min(2, len(items))):
            out.append({"t": "say", "q": "Say it aloud:", "a": clean(ex)})
    elif kind == "listen":
        for q, a, *wrong in day["questions"]:
            out.append(_choose(q, a, wrong, rng=rng))
        if day.get("dictation"):
            out.append({"t": "type", "q": "Listen and type the sentence.", "a": day["dictation"], "say": day["dictation"],
                        "why": day["dictation"]})
        for w, bn in day.get("words", [])[:2]:
            out.append({"t": "say", "q": f"Say the key word ({bn}):", "a": w})
    else:
        for t in day["tasks"]:
            if t[0] == "c":
                out.append(_choose(t[1], t[2], list(t[3:]), rng=rng))
            elif t[0] == "t":
                out.append({"t": "type", "q": t[1], "a": t[2], "accept": list(t[3:]), "why": t[2]})
            else:
                out.append({"t": "say", "q": "Say it aloud:", "a": t[1]})
    return out


def final_test(ch, size=20):
    """A mixed final test drawn from all 30 days."""
    rng = random.Random()
    pool = []
    for n in range(1, len(ch["days"]) + 1):
        pool += [e for e in exercises(ch, n) if e["t"] != "say"]
    rng.shuffle(pool)
    return pool[:size]


def study(ch, n):
    """What the learner reads or hears before the exercises."""
    day = ch["days"][n - 1]
    if ch["kind"] == "words":
        return {"cards": [{"expr": e, "mean": m, "bn": b, "ex": clean(x)} for e, m, b, x in day["items"]]}
    if ch["kind"] == "listen":
        return {"script": day["script"], "words": day.get("words", [])}
    return {"rule": day["rule"], "rule_bn": day.get("rule_bn", ""), "examples": day.get("examples", [])}


def counts(ch):
    if ch["kind"] == "words":
        return sum(len(d["items"]) for d in ch["days"])
    return len(ch["days"])

import json

from django.http import Http404, JsonResponse
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from core.access import locked
from core.utils import learner_required
from growth.engine import award

from . import engine as E
from .content import BY_SLUG, CHALLENGES, LEVELS
from .models import DayResult, Enrollment

PASS = 60


def _challenge(slug):
    ch = BY_SLUG.get(slug)
    if not ch:
        raise Http404
    return ch


def _enrollment(request, slug):
    return Enrollment.objects.filter(learner=request.learner, slug=slug).first()


@learner_required
def home(request):
    mine = {e.slug: e for e in Enrollment.objects.filter(learner=request.learner).prefetch_related("days")}
    rows = []
    for ch in CHALLENGES:
        e = mine.get(ch["slug"])
        rows.append({**ch, "count": E.counts(ch), "enrolled": e, "done": e.days.count() if e else 0})
    groups = [{"name": n, "bn": bn, "rows": [r for r in rows if r["group"] == key]} for key, n, bn in LEVELS]
    return render(request, "challenges/home.html", {"groups": groups})


@learner_required
def detail(request, slug):
    ch = _challenge(slug)
    e = _enrollment(request, slug)
    if request.method == "POST" and not e:
        e = Enrollment.objects.create(learner=request.learner, slug=slug)
        return redirect("challenges:day", slug=slug, n=1)
    results = {r.day: r for r in e.days.all()} if e else {}
    grid = []
    for n, d in enumerate(ch["days"], start=1):
        grid.append({"n": n, "title": d["title"], "result": results.get(n),
                     "open": bool(e) and n <= e.open_day, "free": n <= E.FREE_DAYS})
    done = len(results)
    avg = round(sum(r.score for r in results.values()) / done) if done else 0
    return render(request, "challenges/detail.html", {"ch": ch, "e": e, "grid": grid, "done": done, "avg": avg,
                                                      "count": E.counts(ch), "full": request.family.has_full_access,
                                                      "pass": PASS})


@learner_required
def day(request, slug, n):
    ch = _challenge(slug)
    if not 1 <= n <= len(ch["days"]):
        raise Http404
    e = _enrollment(request, slug)
    if not e:
        return redirect("challenges:detail", slug=slug)
    if n > E.FREE_DAYS and not request.family.has_full_access:
        return locked(request, f"{ch['title']} challenge", f"{ch['title_bn']} চ্যালেঞ্জ")
    if n > e.open_day:
        return render(request, "challenges/wait.html", {"ch": ch, "n": n, "e": e})
    d = ch["days"][n - 1]
    return render(request, "challenges/day.html", {
        "ch": ch, "n": n, "d": d, "study": E.study(ch, n), "e": e,
        "items": E.exercises(ch, n),
        "result": e.days.filter(day=n).first(), "next": n + 1 if n < len(ch["days"]) else None,
    })


@require_POST
@learner_required
def day_done(request, slug, n):
    ch = _challenge(slug)
    e = _enrollment(request, slug)
    if not e or n > e.open_day or not 1 <= n <= len(ch["days"]):
        return JsonResponse({"ok": False}, status=400)
    if n > E.FREE_DAYS and not request.family.has_full_access:
        return JsonResponse({"ok": False}, status=402)
    try:
        score = max(0, min(100, int(json.loads(request.body or "{}").get("score", 0))))
    except (ValueError, TypeError):
        score = 0
    r, created = DayResult.objects.get_or_create(enrollment=e, day=n, defaults={"score": score})
    if not created and score > r.score:
        r.score, r.done_at = score, timezone.now()
        r.save()
    xp = 10 if award(request.learner, 10, f"Challenge day: {ch['title']}", key=f"ch:{slug}:{n}") else 0
    return JsonResponse({"ok": True, "best": max(score, r.score), "xp": xp})


@learner_required
def final(request, slug):
    ch = _challenge(slug)
    e = _enrollment(request, slug)
    if not e or not request.family.has_full_access:
        return redirect("challenges:detail", slug=slug)
    done = e.days.count()
    if done < len(ch["days"]):
        return render(request, "challenges/wait.html", {"ch": ch, "e": e, "final": True, "left": len(ch["days"]) - done})
    if request.method == "POST":
        try:
            score = max(0, min(100, int(json.loads(request.body or "{}").get("score", 0))))
        except (ValueError, TypeError):
            score = 0
        if e.final_score is None or score > e.final_score:
            e.final_score = score
        if score >= PASS and not e.finished_at:
            e.finished_at = timezone.now()
            award(request.learner, 50, f"Challenge finished: {ch['title']}", key=f"ch:{slug}:final")
        e.save()
        return JsonResponse({"ok": True, "passed": score >= PASS, "best": e.final_score})
    return render(request, "challenges/final.html", {"ch": ch, "e": e, "pass": PASS,
                                                     "items": E.final_test(ch)})


@learner_required
def certificate(request, slug):
    ch = _challenge(slug)
    e = _enrollment(request, slug)
    if not e or not e.finished_at:
        return redirect("challenges:detail", slug=slug)
    return render(request, "challenges/certificate.html", {"ch": ch, "e": e, "learner": request.learner})

import datetime as dt
import json

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from core.models import Family, Learner

from . import engine as E
from .content import CHALLENGES, LEVELS
from .models import DayResult, Enrollment

PAID_UNTIL = dt.date.today() + dt.timedelta(days=60)


class ContentTests(TestCase):
    def test_twelve_challenges_of_thirty_days(self):
        self.assertEqual(len(CHALLENGES), 12)
        self.assertEqual(len({c["slug"] for c in CHALLENGES}), 12)
        groups = {k for k, *_ in LEVELS}
        for ch in CHALLENGES:
            with self.subTest(ch=ch["slug"]):
                self.assertEqual(len(ch["days"]), 30)
                self.assertIn(ch["group"], groups)
                self.assertIn(ch["kind"], ("words", "listen", "grammar"))
                for k in ("title", "title_bn", "about", "about_bn", "emoji", "level"):
                    self.assertTrue(ch[k])

    def test_every_day_builds_valid_exercises(self):
        for ch in CHALLENGES:
            for n in range(1, 31):
                with self.subTest(ch=ch["slug"], day=n):
                    ex = E.exercises(ch, n)
                    self.assertGreaterEqual(len(ex), 4)
                    for e in ex:
                        self.assertNotIn("*", e["q"])
                        self.assertNotIn("*", e["a"])
                        if e["t"] == "choose":
                            self.assertIn(e["a"], e["opts"])
                            self.assertGreaterEqual(len(set(e["opts"])), 3)
                    self.assertTrue(E.study(ch, n))
            self.assertEqual(len(E.final_test(ch)), 20)
            self.assertFalse([e for e in E.final_test(ch) if e["t"] == "say"])

    def test_words_examples_mark_the_expression(self):
        for ch in CHALLENGES:
            if ch["kind"] != "words":
                continue
            for d in ch["days"]:
                for expr, mean, bn, ex in d["items"]:
                    self.assertIn("*", ex, (ch["slug"], expr))
                    self.assertTrue(mean and bn)

    def test_gap(self):
        self.assertEqual(E.gap("We *made a decision* fast."), ("We ____ fast.", "made a decision"))
        self.assertEqual(E.gap("He *spends* a lot of *money*."), ("He ____ a lot of money.", "spends"))


class FlowTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.user = User.objects.create_user("ch@example.com", "ch@example.com", "safe-pass-123")
        cls.family = Family.objects.create(name="Test family", owner=cls.user, paid_until=PAID_UNTIL)
        cls.kid = Learner.objects.create(family=cls.family, name="Rafi", role="child", birth_year=2015)

    def setUp(self):
        self.client.force_login(self.user)
        s = self.client.session
        s["learner_id"] = self.kid.pk
        s.save()

    def enroll(self, slug="idioms", days_ago=0):
        self.client.post(reverse("challenges:detail", args=[slug]))
        e = Enrollment.objects.get(learner=self.kid, slug=slug)
        if days_ago:
            e.started_on = dt.date.today() - dt.timedelta(days=days_ago)
            e.save()
        return e

    def test_home_and_detail(self):
        r = self.client.get(reverse("challenges:home"))
        self.assertEqual(r.status_code, 200)
        for ch in CHALLENGES:
            self.assertContains(r, ch["title"])
        self.assertEqual(self.client.get(reverse("challenges:detail", args=["tenses"])).status_code, 200)
        self.assertEqual(self.client.get(reverse("challenges:detail", args=["nope"])).status_code, 404)

    def test_enroll_opens_day_one_only(self):
        self.client.post(reverse("challenges:detail", args=["tenses"]))
        self.assertEqual(Enrollment.objects.filter(learner=self.kid, slug="tenses").count(), 1)
        for slug in [c["slug"] for c in CHALLENGES]:
            self.enroll(slug)
            r = self.client.get(reverse("challenges:day", args=[slug, 1]))
            self.assertEqual(r.status_code, 200, slug)
            self.assertContains(r, "ch-items")
        r = self.client.get(reverse("challenges:day", args=["tenses", 2]))
        self.assertTemplateUsed(r, "challenges/wait.html")

    def test_days_unlock_one_per_day(self):
        e = self.enroll(days_ago=4)
        self.assertEqual(e.open_day, 5)
        self.assertTemplateUsed(self.client.get(reverse("challenges:day", args=["idioms", 5])), "challenges/day.html")
        self.assertTemplateUsed(self.client.get(reverse("challenges:day", args=["idioms", 6])), "challenges/wait.html")

    def test_day_done_saves_best_and_xp_once(self):
        self.enroll()
        url = reverse("challenges:day_done", args=["idioms", 1])
        r = self.client.post(url, json.dumps({"score": 70}), content_type="application/json").json()
        self.assertEqual((r["best"], r["xp"]), (70, 10))
        r = self.client.post(url, json.dumps({"score": 50}), content_type="application/json").json()
        self.assertEqual((r["best"], r["xp"]), (70, 0))
        self.client.post(url, json.dumps({"score": 90}), content_type="application/json")
        self.assertEqual(DayResult.objects.get(day=1).score, 90)
        bad = self.client.post(reverse("challenges:day_done", args=["idioms", 3]), "{}", content_type="application/json")
        self.assertEqual(bad.status_code, 400)

    def test_free_family_gets_two_days(self):
        Family.objects.filter(pk=self.family.pk).update(paid_until=None)
        self.enroll(days_ago=5)
        self.assertEqual(self.client.get(reverse("challenges:day", args=["idioms", 2])).status_code, 200)
        self.assertEqual(self.client.get(reverse("challenges:day", args=["idioms", 3])).status_code, 402)
        r = self.client.post(reverse("challenges:day_done", args=["idioms", 3]), '{"score": 80}', content_type="application/json")
        self.assertEqual(r.status_code, 402)

    def test_final_and_certificate(self):
        e = self.enroll(days_ago=40)
        self.assertRedirects(self.client.get(reverse("challenges:certificate", args=["idioms"])),
                             reverse("challenges:detail", args=["idioms"]))
        self.assertTemplateUsed(self.client.get(reverse("challenges:final", args=["idioms"])), "challenges/wait.html")
        for n in range(1, 31):
            DayResult.objects.create(enrollment=e, day=n, score=80)
        self.assertTemplateUsed(self.client.get(reverse("challenges:final", args=["idioms"])), "challenges/final.html")
        url = reverse("challenges:final", args=["idioms"])
        self.assertFalse(self.client.post(url, '{"score": 40}', content_type="application/json").json()["passed"])
        self.assertTrue(self.client.post(url, '{"score": 85}', content_type="application/json").json()["passed"])
        e.refresh_from_db()
        self.assertEqual(e.final_score, 85)
        self.assertIsNotNone(e.finished_at)
        r = self.client.get(reverse("challenges:certificate", args=["idioms"]))
        self.assertContains(r, "Rafi")
        self.assertContains(r, "Idioms")

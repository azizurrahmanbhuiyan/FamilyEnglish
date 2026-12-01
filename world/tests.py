import re
from datetime import timedelta

from django.contrib.auth.models import User
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from core.models import Family

from . import translate
from .data import countries, guess, normalise_phone
from .models import OneTimeCode, Profile, UiText

SIGNUP = {"first_name": "Amina", "email": "amina@example.com", "family_name": "", "relation": "",
          "password1": "very-safe-pass-9", "password2": "very-safe-pass-9"}


def code_from_mail():
    return re.search(r"\b(\d{6})\b", mail.outbox[-1].subject).group(1)


class PhoneTests(TestCase):
    def test_dial_codes_and_numbers(self):
        by = {c["iso"]: c for c in countries()}
        self.assertEqual(str(by["BD"]["dial"]), "880")
        self.assertEqual(str(by["IN"]["dial"]), "91")
        self.assertEqual(str(by["GB"]["dial"]), "44")
        self.assertGreater(len(by), 200)
        self.assertEqual(normalise_phone("01712-345678", "BD"), "+8801712345678")
        self.assertEqual(normalise_phone("1712345678", "BD"), "+8801712345678")
        self.assertEqual(normalise_phone("07400 123456", "GB"), "+447400123456")
        self.assertIsNone(normalise_phone("12", "BD"))
        self.assertIsNone(normalise_phone("not a number", "IN"))

    def test_guess_from_browser(self):
        rf = self.client.get("/").wsgi_request
        rf.META["HTTP_ACCEPT_LANGUAGE"] = "hi-IN,hi;q=0.9,en;q=0.8"
        self.assertEqual(guess(rf), ("IN", "hi"))
        rf.META["HTTP_ACCEPT_LANGUAGE"] = ""
        self.assertEqual(guess(rf), ("BD", "en"))


class SignupOtpTests(TestCase):
    def signup(self, **extra):
        data = {**SIGNUP, "language": "hi", "country": "IN", "phone": "98765 43210", **extra}
        return self.client.post(reverse("core:signup"), data)

    def test_signup_verify_creates_family_with_country(self):
        r = self.signup()
        self.assertRedirects(r, reverse("world:verify"))
        user = User.objects.get(email="amina@example.com")
        self.assertFalse(user.is_active)
        self.assertFalse(Family.objects.filter(owner=user).exists())
        p = Profile.objects.get(user=user)
        self.assertEqual((p.country, p.phone, p.language), ("IN", "+919876543210", "hi"))
        self.assertIn("FamilyEnglish", mail.outbox[-1].subject)
        self.assertNotIn(code_from_mail(), OneTimeCode.objects.get(user=user).code_hash)  # stored hashed
        r = self.client.post(reverse("world:verify"), {"code": code_from_mail()})
        self.assertRedirects(r, reverse("core:learner_add"))
        user.refresh_from_db()
        self.assertTrue(user.is_active)
        fam = Family.objects.get(owner=user)
        self.assertEqual(fam.country, "IN")
        self.assertFalse(fam.is_free_country)  # paid everywhere by default
        self.assertTrue(Profile.objects.get(user=user).email_verified)

    def test_bad_phone_is_refused(self):
        r = self.signup(phone="123")
        self.assertEqual(r.status_code, 200)
        self.assertFalse(User.objects.filter(email="amina@example.com").exists())

    def test_wrong_code_and_attempt_limit(self):
        self.signup()
        good = code_from_mail()
        bad = "000000" if good != "000000" else "111111"
        for _ in range(OneTimeCode.MAX_ATTEMPTS):
            r = self.client.post(reverse("world:verify"), {"code": bad})
            self.assertEqual(r.status_code, 200)
        r = self.client.post(reverse("world:verify"), {"code": good})
        self.assertEqual(r.status_code, 200)  # too many tries: even the right code stops working
        self.assertFalse(User.objects.get(email="amina@example.com").is_active)

    def test_expired_code(self):
        self.signup()
        OneTimeCode.objects.update(expires_at=timezone.now() - timedelta(seconds=1))
        r = self.client.post(reverse("world:verify"), {"code": code_from_mail()})
        self.assertEqual(r.status_code, 200)
        self.assertFalse(User.objects.get(email="amina@example.com").is_active)

    def test_resend_waits_a_minute(self):
        self.signup()
        n = len(mail.outbox)
        self.client.post(reverse("world:resend"))
        self.assertEqual(len(mail.outbox), n)  # too soon
        OneTimeCode.objects.update(created_at=timezone.now() - timedelta(minutes=2))
        self.client.post(reverse("world:resend"))
        self.assertEqual(len(mail.outbox), n + 1)
        r = self.client.post(reverse("world:verify"), {"code": code_from_mail()})
        self.assertRedirects(r, reverse("core:learner_add"))

    def test_unconfirmed_email_can_sign_up_again(self):
        self.signup()
        r = self.signup(first_name="Amina B")
        self.assertRedirects(r, reverse("world:verify"))
        self.assertEqual(User.objects.filter(email="amina@example.com").count(), 1)


class CodeLoginTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("amina", "amina@example.com", "very-safe-pass-9")
        Profile.objects.create(user=self.user, country="GB", phone="+447400123456", language="en")
        Family.objects.create(owner=self.user, name="A", country="GB")

    def test_login_by_email(self):
        r = self.client.post(reverse("world:login_code"), {"who": "Amina@Example.com", "country": "GB"})
        self.assertRedirects(r, reverse("world:verify"))
        r = self.client.post(reverse("world:verify"), {"code": code_from_mail()})
        self.assertEqual(r.status_code, 302)
        self.assertEqual(int(self.client.session["_auth_user_id"]), self.user.pk)

    def test_login_by_mobile_number(self):
        self.client.post(reverse("world:login_code"), {"who": "07400 123456", "country": "GB"})
        self.client.post(reverse("world:verify"), {"code": code_from_mail()})
        self.assertEqual(int(self.client.session["_auth_user_id"]), self.user.pk)

    def test_unknown_account_does_not_say_so(self):
        r = self.client.post(reverse("world:login_code"), {"who": "nobody@example.com", "country": "GB"}, follow=True)
        self.assertContains(r, "If an account exists")
        self.assertEqual(len(mail.outbox), 0)


class LanguageTests(TestCase):
    def setUp(self):
        translate.forget()

    def test_hand_written_hindi_and_rtl_arabic(self):
        self.client.get(reverse("growth:lang", args=["hi"]))
        r = self.client.get(reverse("core:login"))
        self.assertContains(r, 'lang="hi"')
        self.assertContains(r, "फिर से स्वागत है")
        self.client.get(reverse("growth:lang", args=["ar"]))
        r = self.client.get(reverse("core:login"))
        self.assertContains(r, 'dir="rtl"')
        self.assertContains(r, "مرحبًا بعودتك")

    def test_missing_text_is_queued_and_admin_text_wins(self):
        self.assertEqual(translate.text("A brand new sentence.", "sw"), "A brand new sentence.")
        row = UiText.objects.get(lang="sw", source="A brand new sentence.")
        self.assertEqual(row.text, "")
        row.text, row.origin = "Sentensi mpya kabisa.", UiText.Origin.MANUAL
        row.save()
        translate.forget("sw")
        self.assertEqual(translate.text("A brand new sentence.", "sw"), "Sentensi mpya kabisa.")
        self.assertEqual(translate.text("Hello", "bn", "হ্যালো"), "হ্যালো")
        self.assertEqual(translate.text("Hello", "en"), "Hello")

    def test_language_picker_lists_many(self):
        r = self.client.get(reverse("world:language"))
        self.assertContains(r, "हिन्दी")
        self.assertContains(r, "العربية")
        self.assertContains(r, "Kiswahili")

    def test_outside_bangladesh_first_asks_native_language(self):
        r = self.client.get(reverse("core:signup"), HTTP_ACCEPT_LANGUAGE="en-GB")
        self.assertContains(r, "What is your native language?")
        self.assertContains(r, "Español")
        self.assertContains(r, "🇧🇩")
        self.assertContains(r, "picked%3D1")
        r = self.client.get(reverse("core:signup") + "?picked=1&country=GB", HTTP_ACCEPT_LANGUAGE="en-GB")
        self.assertNotContains(r, "What is your native language?")
        self.assertContains(r, 'id="signup-form"')
        # in Bangladesh the form shows straight away
        self.client.session.flush()
        from django.test import Client
        r = Client().get(reverse("core:signup"), HTTP_ACCEPT_LANGUAGE="bn-BD")
        self.assertContains(r, 'id="signup-form"')

    def test_signup_page_has_dial_codes(self):
        r = self.client.get(reverse("core:signup") + "?picked=1", HTTP_ACCEPT_LANGUAGE="en-GB")
        self.assertRegex(r.content.decode(), r'"dial": "?44"?')
        self.assertContains(r, "(+880)")

    def test_translate_ui_dry_run(self):
        from io import StringIO

        from django.core.management import call_command
        out = StringIO()
        call_command("translate_ui", "--lang", "sw", "--all", "--dry-run", stdout=out)
        self.assertRegex(out.getvalue(), r"Swahili \(sw\): \d{3,} to translate")


class PaidEverywhereTests(TestCase):
    def test_pricing_shows_plans_abroad(self):
        r = self.client.get(reverse("core:pricing"), HTTP_CF_IPCOUNTRY="AE")
        self.assertNotContains(r, "Free in your country for now")
        self.assertFalse(Family(name="x", country="AE").is_free_country)

    @override_settings(FE_FREE_OUTSIDE_BD=True)
    def test_switch_on_makes_abroad_free(self):
        self.assertTrue(Family(name="x", country="AE").is_free_country)
        with self.settings(FE_FREE_OUTSIDE_BD=True):
            r = self.client.get(reverse("core:pricing"), HTTP_CF_IPCOUNTRY="AE")
            self.assertContains(r, "Free in your country for now")
        r = self.client.get(reverse("core:pricing"), HTTP_CF_IPCOUNTRY="BD")
        self.assertNotContains(r, "Free in your country for now")


    def test_bd_family_still_pays(self):
        fam = Family(name="x", country="BD")
        self.assertFalse(fam.is_free_country)


class PasswordTests(TestCase):
    """Forgot password (emailed code) and change password, on the website and in the app API."""

    def setUp(self):
        from django.core.cache import cache
        cache.clear()  # sign-in attempts are rate-limited; start each test fresh
        self.user = User.objects.create_user("rina@example.com", "rina@example.com", "old-pass-word-1")
        self.family = Family.objects.create(name="Rina family", owner=self.user)

    def test_forgot_password_on_the_website(self):
        self.assertContains(self.client.get(reverse("core:login")), "Forgot password?")
        page = self.client.get(reverse("world:login_code") + "?reset=1")
        self.assertContains(page, "Forgot your password?")
        r = self.client.post(reverse("world:login_code"), {"who": "rina@example.com", "country": "BD", "reset": "1"})
        self.assertRedirects(r, reverse("world:verify"))
        r = self.client.post(reverse("world:verify"), {"code": code_from_mail()})
        self.assertRedirects(r, reverse("core:password"))
        page = self.client.get(reverse("core:password"))
        self.assertNotContains(page, "old_password")  # the code proved who it is
        r = self.client.post(reverse("core:password"), {"new_password1": "brand-new-pass-7", "new_password2": "brand-new-pass-7"})
        self.assertRedirects(r, reverse("core:profiles"), fetch_redirect_response=False)
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("brand-new-pass-7"))

    def test_change_password_needs_the_old_one(self):
        self.client.force_login(self.user)
        self.assertContains(self.client.get(reverse("core:password")), "old_password")
        r = self.client.post(reverse("core:password"), {"old_password": "wrong", "new_password1": "brand-new-pass-7",
                                                        "new_password2": "brand-new-pass-7"})
        self.assertEqual(r.status_code, 200)
        r = self.client.post(reverse("core:password"), {"old_password": "old-pass-word-1", "new_password1": "brand-new-pass-7",
                                                        "new_password2": "brand-new-pass-7"})
        self.assertEqual(r.status_code, 302)
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("brand-new-pass-7"))

    def test_app_forgot_and_change_password(self):
        from rest_framework.test import APIClient
        c = APIClient()
        r = c.post("/api/v1/auth/password/code/", {"email": "nobody@example.com"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(mail.outbox), 0)  # same answer, no email
        r = c.post("/api/v1/auth/password/code/", {"email": "Rina@example.com"}, format="json")
        self.assertEqual(r.status_code, 200)
        code = code_from_mail()
        r = c.post("/api/v1/auth/password/reset/", {"email": "rina@example.com", "code": "000000", "password": "brand-new-pass-7"}, format="json")
        self.assertEqual(r.status_code, 400)
        r = c.post("/api/v1/auth/password/reset/", {"email": "rina@example.com", "code": code, "password": "123"}, format="json")
        self.assertEqual(r.status_code, 400)  # too short, and the code still works afterwards
        r = c.post("/api/v1/auth/password/reset/", {"email": "rina@example.com", "code": code, "password": "brand-new-pass-7"}, format="json")
        self.assertEqual(r.status_code, 200)
        token = r.json()["token"]
        login = c.post("/api/v1/auth/login/", {"email": "rina@example.com", "password": "brand-new-pass-7"}, format="json")
        self.assertEqual(login.status_code, 200)
        c.credentials(HTTP_AUTHORIZATION="Token " + token)
        r = c.post("/api/v1/auth/password/change/", {"old": "nope", "new": "another-pass-88"}, format="json")
        self.assertEqual(r.status_code, 400)
        r = c.post("/api/v1/auth/password/change/", {"old": "brand-new-pass-7", "new": "another-pass-88"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("another-pass-88"))


class ManualActivationTests(TestCase):
    """When the sign-up email never arrives, staff can activate the account by hand."""

    def setUp(self):
        self.u = User.objects.create_user("new@example.com", "new@example.com", "a-good-pass-9", first_name="Rumi", is_active=False)

    def test_command_lists_and_activates(self):
        from io import StringIO
        from django.core.management import call_command
        out = StringIO()
        call_command("activate_signup", "--waiting", stdout=out)
        self.assertIn("new@example.com", out.getvalue())
        call_command("activate_signup", "New@Example.com", stdout=StringIO())
        self.u.refresh_from_db()
        self.assertTrue(self.u.is_active)
        self.assertTrue(Family.objects.filter(owner=self.u, name="Rumi's family").exists())
        self.assertTrue(self.client.login(username="new@example.com", password="a-good-pass-9"))

    def test_admin_action(self):
        admin = User.objects.create_superuser("boss@example.com", "boss@example.com", "boss-pass-99")
        self.client.force_login(admin)
        r = self.client.get("/admin/auth/user/?waiting=yes")
        self.assertContains(r, "new@example.com")
        self.assertNotContains(r, "boss@example.com</a>")
        self.client.post("/admin/auth/user/", {"action": "activate_signups", "_selected_action": [self.u.pk]})
        self.u.refresh_from_db()
        self.assertTrue(self.u.is_active)
        self.assertEqual(Family.objects.filter(owner=self.u).count(), 1)


class NoPasswordSuggestionTests(TestCase):
    def test_signup_password_fields_turn_off_suggestions(self):
        from world.forms import GlobalSignupForm
        f = GlobalSignupForm()
        for name in ("password1", "password2"):
            self.assertEqual(f.fields[name].widget.attrs.get("autocomplete"), "off")


class FamilyCodeTests(TestCase):
    """The purchaser gets a family code by email when paying; 5 people can join with it, then it stops."""

    def setUp(self):
        from core.models import PaymentRequest, Plan
        self.owner = User.objects.create_user("buyer@example.com", "buyer@example.com", "very-safe-pass-9", first_name="Rahim")
        self.fam = Family.objects.create(name="Rahim family", owner=self.owner, country="BD")
        mail.outbox.clear()
        PaymentRequest.objects.create(family=self.fam, paid_by=self.owner, plan=Plan.YEAR, amount_bdt=3200,
                                      method="bkash", transaction_id="TX1").confirm()
        self.fam.refresh_from_db()

    def join(self, n, code=None):
        self.client.logout()
        data = {**SIGNUP, "email": f"member{n}@example.com", "first_name": f"Member{n}", "language": "bn",
                "country": "BD", "phone": f"0171{n:07d}", "family_code": code or self.fam.join_code.lower().replace("-", " "),
                "mode": "code"}
        r = self.client.post(reverse("core:signup") + "?code=1", data)
        if r.status_code != 302:
            return r
        return self.client.post(reverse("world:verify"), {"code": code_from_mail()})

    def test_code_is_emailed_to_the_purchaser_on_payment(self):
        self.assertRegex(self.fam.join_code, r"^FAM-[A-HJ-NP-Z2-9]{6}$")
        self.assertIsNotNone(self.fam.join_code_sent_at)
        m = [x for x in mail.outbox if "family code" in x.subject][0]
        self.assertEqual(m.to, ["buyer@example.com"])
        self.assertIn(self.fam.join_code, m.body)

    def test_five_members_join_then_the_code_stops(self):
        for n in range(1, 6):
            r = self.join(n)
            self.assertEqual(r.status_code, 302, n)
            u = User.objects.get(email=f"member{n}@example.com")
            self.assertEqual(u.own_learner.family, self.fam)
            self.assertFalse(Family.objects.filter(owner=u).exists())
        self.fam.refresh_from_db()
        self.assertEqual((self.fam.join_uses, self.fam.join_left), (5, 0))
        r = self.join(6)
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "already been used 5 times")
        self.assertFalse(User.objects.filter(email="member6@example.com").exists())

    def test_wrong_code_and_no_replacement(self):
        r = self.join(1, code="FAM-AAAAAA")
        self.assertContains(r, "not right")
        self.join(2)
        member = User.objects.get(email="member2@example.com")
        # the purchaser can't delete a member's profile to free the slot
        self.client.force_login(self.owner)
        self.client.post(reverse("core:learner_delete", args=[member.own_learner.pk]))
        self.assertTrue(type(member.own_learner).objects.filter(pk=member.own_learner.pk).exists())
        self.fam.refresh_from_db()
        self.assertEqual(self.fam.join_uses, 1)

    def test_member_sees_only_their_own_profile_and_cannot_pay(self):
        from core.models import Learner
        kid = Learner.objects.create(family=self.fam, name="Kid", birth_year=2016)
        self.join(3)
        member = User.objects.get(email="member3@example.com")
        self.client.force_login(member)
        self.assertRedirects(self.client.get(reverse("core:profiles")), reverse("studio:today"), fetch_redirect_response=False)
        self.assertEqual(self.client.get(reverse("core:choose", args=[kid.pk])).status_code, 404)
        self.assertRedirects(self.client.get(reverse("core:pay")), reverse("studio:today"), fetch_redirect_response=False)
        self.assertRedirects(self.client.get(reverse("core:family")), reverse("studio:today"), fetch_redirect_response=False)
        self.assertTrue(member.own_learner.family.has_full_access)

    def test_purchaser_sees_code_on_family_page(self):
        self.client.force_login(self.owner)
        r = self.client.get(reverse("core:family"))
        self.assertContains(r, self.fam.join_code)
        self.assertContains(r, "5 of 5 uses left")

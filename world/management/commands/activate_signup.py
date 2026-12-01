"""python manage.py activate_signup someone@gmail.com [more emails…]
python manage.py activate_signup --waiting      (list accounts still waiting for their code)

Finishes a sign-up by hand when the email code never arrived."""

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db.models import Q

from world.otp import activate_signup


class Command(BaseCommand):
    help = "Activate sign-ups whose email code never arrived."

    def add_arguments(self, parser):
        parser.add_argument("emails", nargs="*")
        parser.add_argument("--waiting", action="store_true", help="List accounts waiting for their code")

    def handle(self, *args, emails, waiting, **options):
        User = get_user_model()
        if waiting or not emails:
            rows = User.objects.filter(is_active=False).order_by("-date_joined")
            self.stdout.write(f"{rows.count()} account(s) waiting for their code:")
            for u in rows:
                self.stdout.write(f"  {u.email}  (joined {u.date_joined:%d %b %Y %H:%M})")
            return
        for email in emails:
            user = User.objects.filter(Q(email__iexact=email) | Q(username__iexact=email)).first()
            if not user:
                self.stdout.write(self.style.ERROR(f"No account for {email}"))
                continue
            family = activate_signup(user)
            self.stdout.write(self.style.SUCCESS(f"Activated {user.email} — family: {family.name}. "
                                                 "They can sign in with their email and password now."))

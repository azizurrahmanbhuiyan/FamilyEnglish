"""Check that sign-up codes can be emailed: python manage.py email_check you@example.com

Tries each way of sending separately (SMTP from .env, then the server's sendmail) and says which works.
"""

from django.conf import settings
from django.core.mail import EmailMessage
from django.core.mail.backends.smtp import EmailBackend as SMTPBackend
from django.core.management.base import BaseCommand

from familyenglish.mail import SendmailBackend, sendmail_path


class Command(BaseCommand):
    help = "Send a test email by SMTP and by sendmail, and report which works."

    def add_arguments(self, parser):
        parser.add_argument("to")

    def handle(self, to, **opts):
        ok_any = False
        self.stdout.write(f"From: {settings.DEFAULT_FROM_EMAIL}")
        msg = lambda how: EmailMessage(f"FamilyEnglish test ({how})",
                                       f"This test email was sent by {how}. If you can read it, sign-up codes will arrive.",
                                       None, [to])
        if settings.EMAIL_HOST:
            self.stdout.write(f"1) SMTP {settings.EMAIL_HOST}:{settings.EMAIL_PORT} as {settings.EMAIL_HOST_USER or '(no user)'} …")
            try:
                SMTPBackend(fail_silently=False).send_messages([msg("SMTP")])
                self.stdout.write(self.style.SUCCESS("   SMTP works."))
                ok_any = True
            except Exception as exc:
                self.stdout.write(self.style.ERROR(f"   SMTP failed: {exc}"))
        else:
            self.stdout.write("1) SMTP: not set (FE_EMAIL_HOST is empty) — skipped.")
        path = sendmail_path()
        if path:
            self.stdout.write(f"2) sendmail ({path}) …")
            try:
                SendmailBackend(fail_silently=False).send_messages([msg("sendmail")])
                self.stdout.write(self.style.SUCCESS("   sendmail accepted the email."))
                ok_any = True
            except Exception as exc:
                self.stdout.write(self.style.ERROR(f"   sendmail failed: {exc}"))
        else:
            self.stdout.write("2) sendmail: not found on this server.")
        if ok_any:
            self.stdout.write(self.style.SUCCESS(f"Done. Check {to} (and its spam folder) in a minute."))
        else:
            self.stdout.write(self.style.ERROR("No way of sending worked. See the errors above."))

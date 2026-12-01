"""Email that keeps working: SMTP first, then the server's own sendmail.

On cPanel hosting the account can always hand mail to Exim through /usr/sbin/sendmail, even when
the SMTP settings in .env are empty or wrong. So the sign-up and sign-in codes go out automatically:

1. If FE_EMAIL_HOST is set, try SMTP (with FE_EMAIL_USER / FE_EMAIL_PASSWORD).
2. If that is not set, or it fails, pipe the message to sendmail (FE_SENDMAIL, default /usr/sbin/sendmail).
3. If neither exists (a developer's laptop), print the email to the console.
Every failure is logged, so `python manage.py email_check` and the error log show what went wrong.
"""

import logging
import os
import shutil
import subprocess
from email.utils import parseaddr

from django.conf import settings
from django.core.mail.backends.base import BaseEmailBackend
from django.core.mail.backends.console import EmailBackend as ConsoleBackend
from django.core.mail.backends.smtp import EmailBackend as SMTPBackend

log = logging.getLogger("familyenglish.mail")


def sendmail_path():
    p = getattr(settings, "SENDMAIL_PATH", "") or "/usr/sbin/sendmail"
    if os.path.exists(p) and os.access(p, os.X_OK):
        return p
    return shutil.which("sendmail") or ""


class SendmailBackend(BaseEmailBackend):
    def send_messages(self, messages):
        path = sendmail_path()
        if not path:
            if not self.fail_silently:
                raise OSError("sendmail was not found on this server")
            return 0
        sent = 0
        for m in messages:
            sender = parseaddr(m.from_email or settings.DEFAULT_FROM_EMAIL)[1]
            cmd = [path, "-t", "-i"] + (["-f", sender] if sender else [])
            try:
                p = subprocess.run(cmd, input=m.message().as_bytes(linesep="\n"), capture_output=True, timeout=30)
            except Exception as exc:
                if not self.fail_silently:
                    raise
                log.warning("sendmail failed: %s", exc)
                continue
            if p.returncode == 0:
                sent += 1
            elif not self.fail_silently:
                raise OSError(f"sendmail exit {p.returncode}: {p.stderr.decode(errors='replace')[:300]}")
        return sent


class AutoBackend(BaseEmailBackend):
    def send_messages(self, messages):
        if not messages:
            return 0
        errors = []
        if settings.EMAIL_HOST:
            try:
                n = SMTPBackend(fail_silently=False).send_messages(messages)
                if n:
                    return n
            except Exception as exc:
                errors.append(f"SMTP {settings.EMAIL_HOST}:{settings.EMAIL_PORT}: {exc}")
                log.warning("SMTP failed, trying sendmail: %s", exc)
        if sendmail_path():
            try:
                return SendmailBackend(fail_silently=False).send_messages(messages)
            except Exception as exc:
                errors.append(f"sendmail: {exc}")
                log.warning("sendmail failed: %s", exc)
        elif not settings.EMAIL_HOST:
            return ConsoleBackend(fail_silently=True).send_messages(messages)
        if errors and not self.fail_silently:
            raise OSError("; ".join(errors))
        return 0

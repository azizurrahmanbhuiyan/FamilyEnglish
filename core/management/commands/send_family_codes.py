"""Give every family that has a paid plan its family code and email it: python manage.py send_family_codes

New payments get the code automatically; run this once for families who paid before family codes existed.
"""

from django.core.management.base import BaseCommand
from django.utils import timezone

from core.models import Family


class Command(BaseCommand):
    help = "Create and email family codes for paid families that don't have one yet."

    def handle(self, *args, **opts):
        n = 0
        for fam in Family.objects.filter(paid_until__gte=timezone.localdate(), join_code_sent_at__isnull=True):
            fam.ensure_join_code()
            n += 1
            sent = "emailed" if fam.join_code_sent_at else "NOT emailed (check email settings)"
            self.stdout.write(f"{fam.name}: {fam.join_code} — {sent} to {fam.owner.email}")
        self.stdout.write(self.style.SUCCESS(f"Done: {n} families."))

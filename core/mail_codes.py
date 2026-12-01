"""Email the family code to the purchaser."""

import logging

from django.conf import settings
from django.core.mail import send_mail

log = logging.getLogger(__name__)


def send_family_code(family):
    owner = family.owner
    if not owner.email:
        return False
    site = getattr(settings, "SITE_URL", "https://familyenglish.global").rstrip("/")
    body = (
        f"Assalamu alaikum {owner.first_name or ''},\n\n"
        f"Thank you for buying the FamilyEnglish family plan.\n\n"
        f"Your family code is:  {family.join_code}\n\n"
        f"Up to {family.JOIN_CODE_USES} family members can use it to get their own login, free, inside your plan:\n"
        f"1. Open {site}/signup/?code=1\n"
        f"2. Tap 'I have a family code' and type {family.join_code}\n"
        f"3. Fill in their own name, email and password, then the 6-digit email code.\n\n"
        f"Each use counts once and can't be undone, so give the code only to your own family.\n\n"
        f"———\n\n"
        f"ফ্যামিলিইংলিশ ফ্যামিলি প্ল্যান কেনার জন্য ধন্যবাদ।\n\n"
        f"আপনার ফ্যামিলি কোড:  {family.join_code}\n\n"
        f"পরিবারের সর্বোচ্চ {family.JOIN_CODE_USES} জন এই কোড দিয়ে নিজের আলাদা লগইন পাবেন, আপনার প্ল্যানের ভেতরেই, বিনামূল্যে:\n"
        f"১. {site}/signup/?code=1 খুলুন\n"
        f"২. 'আমার ফ্যামিলি কোড আছে' চেপে {family.join_code} লিখুন\n"
        f"৩. নিজের নাম, ইমেইল ও পাসওয়ার্ড দিন, তারপর ইমেইলে আসা ৬ সংখ্যার কোড।\n\n"
        f"প্রতিবার ব্যবহার একবার গণনা হয় এবং ফেরত হয় না, তাই কোডটি শুধু নিজের পরিবারকে দিন।\n\nFamilyEnglish"
    )
    try:
        send_mail(f"Your FamilyEnglish family code: {family.join_code}", body, None, [owner.email], fail_silently=False)
        return True
    except Exception:  # pragma: no cover - mail server problems
        log.exception("Could not email the family code")
        return False

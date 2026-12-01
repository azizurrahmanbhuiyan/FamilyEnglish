from .utils import get_active_learner, get_family


def family_context(request):
    from django.conf import settings
    n = settings.FREE_TRIAL_DAYS
    bn_digits = str(n).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))
    free = {"free_days": n,
            "free_en": "Your first month is free" if n == 30 else f"Your first {n} days are free",
            "free_bn": "প্রথম ১ মাস ফ্রি" if n == 30 else f"প্রথম {bn_digits} দিন ফ্রি",
            "ai_family_limit": getattr(settings, "AI_FAMILY_DAILY_LIMIT", 0)}
    if not getattr(request, "user", None) or not request.user.is_authenticated:
        return free
    return {**free,
        "current_family": get_family(request.user),
        "current_learner": get_active_learner(request),
    }

from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect

from .models import Family, Learner


def get_family(user):
    """The family this user owns or co-manages (one family per adult account)."""
    if not user.is_authenticated:
        return None
    fam = Family.objects.filter(owner=user).first()
    if fam:
        return fam
    membership = user.family_memberships.select_related("family").first()
    if membership:
        return membership.family
    own = member_learner(user)
    return own.family if own else None


def member_learner(user):
    """For someone who joined with the family code: their own learner profile (else None)."""
    if not getattr(user, "is_authenticated", False):
        return None
    if Family.objects.filter(owner=user).exists() or user.family_memberships.exists():
        return None
    return Learner.objects.filter(account=user).select_related("family").first()


def visible_learners(user, family):
    """The learners this account may open: everyone for the purchaser and co-managers, only their own for members."""
    own = member_learner(user)
    if own:
        return family.learners.filter(pk=own.pk)
    return family.learners.all()


def get_active_learner(request):
    family = get_family(request.user)
    if not family:
        return None
    own = member_learner(request.user)
    if own:
        request.session["learner_id"] = own.pk
        return own
    learner_id = request.session.get("learner_id")
    if not learner_id:
        return None
    return Learner.objects.filter(id=learner_id, family=family).first()


def family_required(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("core:login")
        family = get_family(request.user)
        if not family:
            messages.info(request, "Create your family account first.")
            return redirect("core:family_create")
        request.family = family
        return view(request, *args, **kwargs)
    return wrapper


def owner_only(view):
    """Family settings and payments: not for members who joined with the family code."""
    @wraps(view)
    @family_required
    def wrapper(request, *args, **kwargs):
        if member_learner(request.user):
            messages.info(request, "Only the person who bought the plan can do this. / শুধু প্ল্যান ক্রেতা এটি করতে পারেন।")
            return redirect("studio:today")
        return view(request, *args, **kwargs)
    return wrapper


def learner_required(view):
    @wraps(view)
    @family_required
    def wrapper(request, *args, **kwargs):
        learner = get_active_learner(request)
        if not learner:
            messages.info(request, "Choose who is learning.")
            return redirect("core:profiles")
        request.learner = learner
        return view(request, *args, **kwargs)
    return wrapper

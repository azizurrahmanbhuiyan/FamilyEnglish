from django.contrib import admin, messages
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin

from .models import OneTimeCode, Profile, UiText

User = get_user_model()


@admin.action(description="Activate sign-up (the email code didn't arrive)")
def activate_signups(modeladmin, request, queryset):
    from .otp import activate_signup
    users = list(queryset)
    for u in users:
        activate_signup(u)
    modeladmin.message_user(request, f"Activated {len(users)} account(s). They can now sign in with the email and "
                                     "password they chose at sign-up.", messages.SUCCESS)


class WaitingFilter(admin.SimpleListFilter):
    title = "sign-up"
    parameter_name = "waiting"

    def lookups(self, request, model_admin):
        return [("yes", "Waiting for email code")]

    def queryset(self, request, queryset):
        if self.value() == "yes":
            return queryset.filter(is_active=False)
        return queryset


admin.site.unregister(User)


@admin.register(User)
class FamilyUserAdmin(UserAdmin):
    list_display = ("email", "first_name", "is_active", "date_joined", "last_login")
    list_filter = (WaitingFilter, "is_active", "is_staff", "date_joined")
    ordering = ("-date_joined",)
    actions = [activate_signups]


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "country", "phone", "language", "email_verified", "phone_verified", "created_at")
    list_filter = ("country", "language", "email_verified", "phone_verified")
    search_fields = ("user__email", "phone")

    @admin.action(description="Activate sign-up (the email code didn't arrive)")
    def activate(self, request, queryset):
        activate_signups(self, request, User.objects.filter(pk__in=queryset.values("user")))

    actions = ["activate"]


@admin.register(OneTimeCode)
class OneTimeCodeAdmin(admin.ModelAdmin):
    list_display = ("user", "purpose", "sent_to", "attempts", "used", "created_at", "expires_at")
    readonly_fields = ("code_hash",)


@admin.register(UiText)
class UiTextAdmin(admin.ModelAdmin):
    list_display = ("lang", "source", "text", "origin", "updated_at")
    list_filter = ("lang", "origin")
    search_fields = ("source", "text")
    list_editable = ("text",)

    def save_model(self, request, obj, form, change):
        if obj.text:
            obj.origin = UiText.Origin.MANUAL
        super().save_model(request, obj, form, change)
        from .translate import forget
        forget(obj.lang)

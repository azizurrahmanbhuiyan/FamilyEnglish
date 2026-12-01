from django.contrib import admin

from .models import DayResult, Enrollment


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("learner", "slug", "started_on", "final_score", "finished_at")
    list_filter = ("slug",)


admin.site.register(DayResult)

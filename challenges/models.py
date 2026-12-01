from django.db import models
from django.utils import timezone

from core.models import Learner


class Enrollment(models.Model):
    """A learner who has started a 30-day challenge. One new day opens each day from started_on."""
    learner = models.ForeignKey(Learner, on_delete=models.CASCADE, related_name="challenges")
    slug = models.CharField(max_length=40)
    started_on = models.DateField(default=timezone.localdate)
    final_score = models.PositiveSmallIntegerField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True, help_text="When the final test was passed")

    class Meta:
        unique_together = [("learner", "slug")]
        ordering = ["-started_on"]

    def __str__(self):
        return f"{self.learner} · {self.slug}"

    @property
    def open_day(self):
        """The highest day the learner may open today (1–30)."""
        return max(1, min(30, (timezone.localdate() - self.started_on).days + 1))


class DayResult(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name="days")
    day = models.PositiveSmallIntegerField()
    score = models.PositiveSmallIntegerField(default=0)
    done_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = [("enrollment", "day")]
        ordering = ["day"]

from django.conf import settings
from django.db import models


class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Notification(TimestampedModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications',
    )
    title = models.CharField(max_length=120)
    message = models.TextField()
    link = models.URLField(blank=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} - {'Read' if self.is_read else 'Unread'}"

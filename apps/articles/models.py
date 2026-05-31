from django.conf import settings
from django.db import models
from django.utils.text import slugify
from apps.core.models import TimestampedModel


class Article(TimestampedModel):
    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True)
    excerpt = models.CharField(max_length=280, blank=True)
    image = models.ImageField(upload_to='article_images/', blank=True, null=True)
    content = models.TextField()
    source_url = models.URLField(blank=True, null=True)
    source_name = models.CharField(max_length=200, blank=True)
    summary = models.TextField(blank=True)
    imported = models.BooleanField(default=False)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='articles',
    )
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        verbose_name = 'Artikel'
        verbose_name_plural = 'Artikel'
        ordering = ['-published_at', '-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

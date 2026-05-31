from django.conf import settings
from django.db import models
from apps.core.models import TimestampedModel


class WasteCategory(TimestampedModel):
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Kategori Sampah'
        verbose_name_plural = 'Kategori Sampah'

    def __str__(self):
        return self.name


class WasteTransaction(TimestampedModel):
    STATUS_PENDING = 'pending'
    STATUS_ACCEPTED = 'accepted'
    STATUS_PICKED_UP = 'picked_up'
    STATUS_COMPLETED = 'completed'
    STATUS_REJECTED = 'rejected'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Menunggu'),
        (STATUS_ACCEPTED, 'Diterima Mitra'),
        (STATUS_PICKED_UP, 'Dalam Penjemputan'),
        (STATUS_COMPLETED, 'Selesai'),
        (STATUS_REJECTED, 'Ditolak'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='waste_transactions',
    )
    partner = models.ForeignKey(
        'partners.PartnerProfile',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='waste_transactions',
    )
    category = models.ForeignKey(
        WasteCategory,
        on_delete=models.PROTECT,
        related_name='transactions',
    )
    title = models.CharField(max_length=160)
    description = models.TextField(blank=True)
    weight_kg = models.DecimalField(max_digits=8, decimal_places=2)
    photo = models.ImageField(upload_to='waste_photos/', blank=True, null=True)
    status = models.CharField(
        max_length=24,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )
    price_estimate = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    pickup_address = models.TextField()

    class Meta:
        verbose_name = 'Transaksi Sampah'
        verbose_name_plural = 'Transaksi Sampah'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} ({self.get_status_display()})"

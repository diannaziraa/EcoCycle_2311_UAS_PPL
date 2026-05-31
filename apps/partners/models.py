from django.conf import settings
from django.db import models
from apps.core.models import TimestampedModel


class PartnerProfile(TimestampedModel):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='partner_profile',
    )
    company_name = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    phone = models.CharField(max_length=32, blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=120, blank=True)
    is_active = models.BooleanField(default=True)
    approved = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Mitra Daur Ulang'
        verbose_name_plural = 'Mitra Daur Ulang'

    def __str__(self):
        return self.company_name or self.user.username


class PickupSchedule(TimestampedModel):
    STATUS_REQUESTED = 'requested'
    STATUS_CONFIRMED = 'confirmed'
    STATUS_COMPLETED = 'completed'
    STATUS_CANCELLED = 'cancelled'

    STATUS_CHOICES = [
        (STATUS_REQUESTED, 'Dijadwalkan'),
        (STATUS_CONFIRMED, 'Dikonfirmasi'),
        (STATUS_COMPLETED, 'Selesai'),
        (STATUS_CANCELLED, 'Dibatalkan'),
    ]

    transaction = models.OneToOneField(
        'waste.WasteTransaction',
        on_delete=models.CASCADE,
        related_name='pickup_schedule',
    )
    partner = models.ForeignKey(
        PartnerProfile,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='pickup_schedules',
    )
    scheduled_date = models.DateTimeField(blank=True, null=True)
    pickup_address = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    status = models.CharField(
        max_length=24,
        choices=STATUS_CHOICES,
        default=STATUS_REQUESTED,
    )

    class Meta:
        verbose_name = 'Jadwal Penjemputan'
        verbose_name_plural = 'Jadwal Penjemputan'

    def __str__(self):
        return f"Jadwal {self.transaction} - {self.get_status_display()}"

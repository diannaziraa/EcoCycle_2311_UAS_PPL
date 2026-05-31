from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class CustomUser(AbstractUser):
    USER = 'user'
    PARTNER = 'partner'
    ADMIN = 'admin'

    ROLE_CHOICES = [
        (USER, 'User Rumah Tangga'),
        (PARTNER, 'Mitra Daur Ulang'),
        (ADMIN, 'Administrator'),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=USER,
        help_text=_('Peran pengguna dalam sistem'),
    )
    phone = models.CharField(max_length=32, blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=120, blank=True)

    class Meta:
        verbose_name = 'Pengguna'
        verbose_name_plural = 'Pengguna'

    def __str__(self):
        return self.get_full_name() or self.username

    @property
    def is_partner(self):
        return self.role == self.PARTNER

    @property
    def is_customer(self):
        return self.role == self.USER

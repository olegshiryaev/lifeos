from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models

from common.db.models import BaseModel


class User(AbstractUser, BaseModel):
    email = models.EmailField(
        unique=True,
        verbose_name="Email",
    )

    first_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Имя",
    )

    last_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Фамилия",
    )

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        ordering = ["-date_joined"]

    def __str__(self) -> str:
        return self.get_full_name() or self.username or self.email


class Profile(BaseModel):
    class Language(models.TextChoices):
        RUSSIAN = "ru", "Русский"
        ENGLISH = "en", "English"

    class MeasurementSystem(models.TextChoices):
        METRIC = "metric", "Метрическая"
        IMPERIAL = "imperial", "Имперская"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name="Пользователь",
    )
    display_name = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Отображаемое имя",
    )
    timezone = models.CharField(
        max_length=64,
        default="Europe/Moscow",
        verbose_name="Часовой пояс",
    )
    language = models.CharField(
        max_length=8,
        choices=Language.choices,
        default=Language.RUSSIAN,
        verbose_name="Язык",
    )
    measurement_system = models.CharField(
        max_length=16,
        choices=MeasurementSystem.choices,
        default=MeasurementSystem.METRIC,
        verbose_name="Система измерений",
    )
    birth_date = models.DateField(
        null=True,
        blank=True,
        verbose_name="Дата рождения",
    )
    height_cm = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        verbose_name="Рост, см",
    )

    class Meta:
        verbose_name = "Профиль"
        verbose_name_plural = "Профили"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.display_name or str(self.user)

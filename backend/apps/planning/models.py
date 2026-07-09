from django.conf import settings
from django.db import models

from common.db.models import BaseModel


class Goal(BaseModel):
    class Category(models.TextChoices):
        HEALTH = "health", "Здоровье"
        FINANCE = "finance", "Финансы"
        WORK = "work", "Работа"
        EDUCATION = "education", "Обучение"
        RELATIONSHIPS = "relationships", "Отношения"
        HOME = "home", "Дом"
        OTHER = "other", "Другое"

    class Status(models.TextChoices):
        ACTIVE = "active", "Активна"
        PAUSED = "paused", "На паузе"
        COMPLETED = "completed", "Завершена"
        CANCELED = "canceled", "Отменена"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="goals",
        verbose_name="Пользователь",
    )
    title = models.CharField(
        max_length=255,
        verbose_name="Название",
    )
    description = models.TextField(
        blank=True,
        verbose_name="Описание",
    )
    category = models.CharField(
        max_length=32,
        choices=Category.choices,
        default=Category.OTHER,
        verbose_name="Категория",
    )
    status = models.CharField(
        max_length=32,
        choices=Status.choices,
        default=Status.ACTIVE,
        verbose_name="Статус",
    )
    deadline = models.DateField(
        null=True,
        blank=True,
        verbose_name="Дедлайн",
    )
    completed_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Дата завершения",
    )

    class Meta:
        verbose_name = "Цель"
        verbose_name_plural = "Цели"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["user", "status"]),
            models.Index(fields=["user", "category"]),
        ]

    def __str__(self) -> str:
        return self.title

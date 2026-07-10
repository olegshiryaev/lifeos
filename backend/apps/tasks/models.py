from django.conf import settings
from django.db import models

from common.db.models import BaseModel


class Task(BaseModel):
    class Status(models.TextChoices):
        INBOX = "inbox", "Inbox"
        PLANNED = "planned", "Запланирована"
        TODAY = "today", "Сегодня"
        IN_PROGRESS = "in_progress", "В работе"
        COMPLETED = "completed", "Завершена"
        CANCELLED = "cancelled", "Отменена"
        ARCHIVED = "archived", "В архиве"

    class Priority(models.TextChoices):
        LOW = "low", "Низкий"
        MEDIUM = "medium", "Средний"
        HIGH = "high", "Высокий"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tasks",
        verbose_name="Пользователь",
    )
    goal = models.ForeignKey(
        "planning.Goal",
        on_delete=models.SET_NULL,
        related_name="tasks",
        null=True,
        blank=True,
        verbose_name="Цель",
    )
    title = models.CharField(
        max_length=255,
        verbose_name="Название",
    )
    description = models.TextField(
        blank=True,
        verbose_name="Описание",
    )
    status = models.CharField(
        max_length=32,
        choices=Status.choices,
        default=Status.INBOX,
        verbose_name="Статус",
    )
    priority = models.CharField(
        max_length=16,
        choices=Priority.choices,
        default=Priority.MEDIUM,
        verbose_name="Приоритет",
    )
    due_date = models.DateField(
        null=True,
        blank=True,
        verbose_name="Срок",
    )
    completed_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Дата завершения",
    )

    class Meta:
        verbose_name = "Задача"
        verbose_name_plural = "Задачи"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["user", "status"]),
            models.Index(fields=["user", "due_date"]),
            models.Index(fields=["user", "priority"]),
        ]

    def __str__(self) -> str:
        return self.title

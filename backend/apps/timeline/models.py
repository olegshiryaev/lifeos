from django.conf import settings
from django.db import models

from common.db.models import BaseModel


class TimelineEvent(BaseModel):
    class EventType(models.TextChoices):
        PROFILE_CREATED = "profile.created", "Профиль создан"
        PROFILE_UPDATED = "profile.updated", "Профиль обновлён"

        GOAL_CREATED = "goal.created", "Цель создана"
        GOAL_UPDATED = "goal.updated", "Цель обновлена"
        GOAL_COMPLETED = "goal.completed", "Цель завершена"
        GOAL_CANCELED = "goal.canceled", "Цель отменена"

        TASK_CREATED = "task.created", "Задача создана"
        TASK_UPDATED = "task.updated", "Задача обновлена"
        TASK_COMPLETED = "task.completed", "Задача завершена"
        TASK_DELETED = "task.deleted", "Задача удалена"
        TASK_MOVED_TO_TODAY = "task.moved_to_today", "Задача перенесена на сегодня"
        TASK_OVERDUE = "task.overdue", "Задача просрочена"

        SYSTEM = "system", "Системное событие"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="timeline_events",
        verbose_name="Пользователь",
    )
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="timeline_actions",
        null=True,
        blank=True,
        verbose_name="Инициатор",
    )
    event_type = models.CharField(
        max_length=64,
        choices=EventType.choices,
        verbose_name="Тип события",
    )
    title = models.CharField(
        max_length=255,
        verbose_name="Заголовок",
    )
    description = models.TextField(
        blank=True,
        verbose_name="Описание",
    )
    payload = models.JSONField(
        default=dict,
        blank=True,
        verbose_name="Данные события",
    )
    occurred_at = models.DateTimeField(
        db_index=True,
        verbose_name="Когда произошло",
    )

    class Meta:
        verbose_name = "Событие ленты"
        verbose_name_plural = "События ленты"
        ordering = ["-occurred_at", "-created_at"]
        indexes = [
            models.Index(fields=["user", "-occurred_at"]),
            models.Index(fields=["event_type"]),
        ]

    def __str__(self) -> str:
        return f"{self.title} — {self.user}"

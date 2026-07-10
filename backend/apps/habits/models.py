import uuid

from django.conf import settings
from django.db import models


class Habit(models.Model):
    class HabitType(models.TextChoices):
        BOOLEAN = "boolean", "Да / нет"
        COUNTER = "counter", "Счётчик"
        NUMBER = "number", "Числовое значение"
        DURATION = "duration", "Длительность"
        RATING = "rating", "Оценка"

    class ScheduleType(models.TextChoices):
        EVERY_DAY = "every_day", "Каждый день"
        WEEKDAYS = "weekdays", "По будням"
        CUSTOM = "custom", "По выбранным дням"

    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
        db_index=True,
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="habits",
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
    habit_type = models.CharField(
        max_length=20,
        choices=HabitType.choices,
        default=HabitType.BOOLEAN,
        verbose_name="Тип привычки",
    )
    schedule_type = models.CharField(
        max_length=20,
        choices=ScheduleType.choices,
        default=ScheduleType.EVERY_DAY,
        verbose_name="Расписание",
    )
    custom_days = models.JSONField(
        default=list,
        blank=True,
        verbose_name="Выбранные дни недели",
        help_text=("Список ISO-дней недели: 1 — понедельник, 7 — воскресенье."),
    )
    target_value = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Целевое значение",
    )
    unit = models.CharField(
        max_length=32,
        blank=True,
        verbose_name="Единица измерения",
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="Активна",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Создана",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Обновлена",
    )

    class Meta:
        ordering = ("created_at",)
        verbose_name = "Привычка"
        verbose_name_plural = "Привычки"
        constraints = [
            models.UniqueConstraint(
                fields=("user", "title"),
                name="unique_habit_title_per_user",
            ),
        ]

    def __str__(self) -> str:
        return self.title


class HabitEntry(models.Model):
    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
        db_index=True,
    )
    habit = models.ForeignKey(
        Habit,
        on_delete=models.CASCADE,
        related_name="entries",
        verbose_name="Привычка",
    )
    date = models.DateField(
        verbose_name="Дата",
    )
    completed = models.BooleanField(
        default=True,
        verbose_name="Выполнено",
    )
    completed_at = models.DateTimeField(
        verbose_name="Время выполнения",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Создана",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Обновлена",
    )

    class Meta:
        ordering = ("-date", "-completed_at")
        verbose_name = "Выполнение привычки"
        verbose_name_plural = "Выполнения привычек"
        constraints = [
            models.UniqueConstraint(
                fields=("habit", "date"),
                name="unique_habit_entry_per_date",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.habit.title} — {self.date}"

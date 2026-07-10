from django.core.exceptions import ObjectDoesNotExist
from django.utils import timezone

from apps.home.contracts import (
    FocusCard,
    GoalsCard,
    GreetingCard,
    HomeDashboard,
    QuickAction,
    TimelineItem,
    TodayCard,
)
from apps.planning.selectors import GoalSelector
from apps.tasks.selectors import TaskSelector
from apps.timeline.selectors import TimelineEventSelector
from apps.users.models import User

_WEEKDAYS_RU = (
    "Понедельник",
    "Вторник",
    "Среда",
    "Четверг",
    "Пятница",
    "Суббота",
    "Воскресенье",
)


class HomeService:
    @staticmethod
    def for_user(user: User) -> HomeDashboard:
        current_datetime = timezone.localtime()
        current_date = current_datetime.date()

        active_goals_count = GoalSelector.active_for_user(user).count()
        completed_goals_count = GoalSelector.completed_for_user(user).count()
        goals_count = active_goals_count + completed_goals_count

        completion_rate = (
            round(completed_goals_count / goals_count * 100) if goals_count else 0
        )

        task_summary = TaskSelector.summary_for_user(
            user,
            current_date=current_date,
        )

        timeline = tuple(
            TimelineItem(
                title=event.title,
                description=event.description,
                event_type=event.event_type,
                occurred_at=event.occurred_at,
            )
            for event in TimelineEventSelector.latest_for_user(
                user,
                limit=10,
            )
        )

        return HomeDashboard(
            greeting=GreetingCard(
                message=(
                    f"{HomeService._get_greeting(current_datetime.hour)}, "
                    f"{HomeService._get_display_name(user)}"
                ),
                date=current_date,
                weekday=_WEEKDAYS_RU[current_date.weekday()],
            ),
            focus=FocusCard(),
            today=TodayCard(
                tasks=task_summary["today"],
                events=0,
                habits=0,
            ),
            goals=GoalsCard(
                active=active_goals_count,
                completed=completed_goals_count,
                completion_rate=completion_rate,
            ),
            timeline=timeline,
            quick_actions=(
                QuickAction(type="task", label="Новая задача"),
                QuickAction(type="goal", label="Новая цель"),
                QuickAction(type="note", label="Новая заметка"),
            ),
        )

    @staticmethod
    def _get_display_name(user: User) -> str:
        try:
            profile_display_name = user.profile.display_name.strip()
        except ObjectDoesNotExist:
            profile_display_name = ""

        return (
            profile_display_name
            or user.first_name.strip()
            or user.username
            or user.email
        )

    @staticmethod
    def _get_greeting(hour: int) -> str:
        if 5 <= hour < 12:
            return "Доброе утро"
        if 12 <= hour < 18:
            return "Добрый день"
        if 18 <= hour < 23:
            return "Добрый вечер"
        return "Доброй ночи"

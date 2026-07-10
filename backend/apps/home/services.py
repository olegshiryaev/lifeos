from datetime import date

from apps.home.contracts import (
    FocusCard,
    GoalsCard,
    GreetingCard,
    HomeDashboard,
    QuickAction,
    TodayCard,
)
from apps.planning.selectors import GoalSelector
from apps.timeline.selectors import TimelineEventSelector
from apps.users.models import User


class HomeService:
    @staticmethod
    def for_user(user: User) -> HomeDashboard:
        active = GoalSelector.active_for_user(user).count()
        completed = GoalSelector.completed_for_user(user).count()

        total = active + completed
        completion_rate = int(completed / total * 100) if total else 0

        timeline = tuple(
            __import__("apps.home.contracts", fromlist=["TimelineItem"]).TimelineItem(
                title=e.title,
                description=e.description,
                event_type=e.event_type,
                occurred_at=e.occurred_at,
            )
            for e in TimelineEventSelector.latest_for_user(user, limit=10)
        )

        return HomeDashboard(
            greeting=GreetingCard(
                message=f"Доброе утро, {user.first_name or user.username}",
                date=date.today(),
                weekday=date.today().strftime("%A"),
            ),
            focus=FocusCard(),
            today=TodayCard(),
            goals=GoalsCard(
                active=active,
                completed=completed,
                completion_rate=completion_rate,
            ),
            timeline=timeline,
            quick_actions=(
                QuickAction(type="task", label="Новая задача"),
                QuickAction(type="goal", label="Новая цель"),
                QuickAction(type="note", label="Новая заметка"),
            ),
        )

from django.db.models import QuerySet

from apps.timeline.models import TimelineEvent
from apps.users.models import User


class TimelineEventSelector:
    @staticmethod
    def for_user(user: User) -> QuerySet[TimelineEvent]:
        return (
            TimelineEvent.objects.filter(user=user)
            .select_related("user", "actor")
            .order_by("-occurred_at", "-created_at")
        )

    @staticmethod
    def latest_for_user(user: User, *, limit: int = 20) -> list[TimelineEvent]:
        return list(TimelineEventSelector.for_user(user)[:limit])

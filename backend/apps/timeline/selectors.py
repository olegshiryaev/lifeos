from django.db.models import QuerySet

from apps.timeline.models import TimelineEvent
from apps.users.models import User


class TimelineEventSelector:
    @staticmethod
    def for_user(user: User) -> QuerySet[TimelineEvent]:
        return TimelineEvent.objects.filter(user=user)

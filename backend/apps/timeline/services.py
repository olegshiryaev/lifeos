from typing import Any

from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils import timezone

from apps.timeline.models import TimelineEvent

User = get_user_model()


class TimelineService:
    @staticmethod
    @transaction.atomic
    def record(
        *,
        user: User,
        event_type: str,
        title: str,
        actor: User | None = None,
        description: str = "",
        payload: dict[str, Any] | None = None,
    ) -> TimelineEvent:
        return TimelineEvent.objects.create(
            user=user,
            actor=actor or user,
            event_type=event_type,
            title=title,
            description=description,
            payload=payload or {},
            occurred_at=timezone.now(),
        )

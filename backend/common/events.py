from dataclasses import dataclass, field
from typing import Any

from apps.users.models import User


@dataclass(frozen=True, kw_only=True)
class DomainEvent:
    user: User
    actor: User | None = None
    title: str
    description: str = ""
    payload: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, kw_only=True)
class GoalCreatedEvent(DomainEvent):
    event_type: str = "goal.created"


@dataclass(frozen=True, kw_only=True)
class GoalCompletedEvent(DomainEvent):
    event_type: str = "goal.completed"

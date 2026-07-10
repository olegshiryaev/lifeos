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


@dataclass(frozen=True, kw_only=True)
class TaskCreatedEvent(DomainEvent):
    event_type: str = "task.created"


@dataclass(frozen=True, kw_only=True)
class TaskUpdatedEvent(DomainEvent):
    event_type: str = "task.updated"


@dataclass(frozen=True, kw_only=True)
class TaskCompletedEvent(DomainEvent):
    event_type: str = "task.completed"


@dataclass(frozen=True, kw_only=True)
class TaskMovedToTodayEvent(DomainEvent):
    event_type: str = "task.moved_to_today"


@dataclass(frozen=True, kw_only=True)
class TaskDeletedEvent(DomainEvent):
    event_type: str = "task.deleted"

from dataclasses import asdict, dataclass, field
from datetime import date, datetime
from typing import Any


@dataclass(frozen=True, slots=True, kw_only=True)
class GreetingCard:
    message: str
    date: date
    weekday: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FocusCard:
    title: str | None = None
    subtitle: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class TodayCard:
    tasks: int = 0
    events: int = 0
    habits: int = 0

    def __post_init__(self) -> None:
        if self.tasks < 0:
            raise ValueError("tasks cannot be negative")
        if self.events < 0:
            raise ValueError("events cannot be negative")
        if self.habits < 0:
            raise ValueError("habits cannot be negative")


@dataclass(frozen=True, slots=True, kw_only=True)
class GoalsCard:
    active: int = 0
    completed: int = 0
    completion_rate: int = 0

    def __post_init__(self) -> None:
        if self.active < 0:
            raise ValueError("active cannot be negative")
        if self.completed < 0:
            raise ValueError("completed cannot be negative")
        if not 0 <= self.completion_rate <= 100:
            raise ValueError("completion_rate must be between 0 and 100")


@dataclass(frozen=True, slots=True, kw_only=True)
class TimelineItem:
    title: str
    description: str
    event_type: str
    occurred_at: datetime


@dataclass(frozen=True, slots=True, kw_only=True)
class QuickAction:
    type: str
    label: str


@dataclass(frozen=True, slots=True, kw_only=True)
class HomeDashboard:
    greeting: GreetingCard
    focus: FocusCard
    today: TodayCard
    goals: GoalsCard
    timeline: tuple[TimelineItem, ...] = field(default_factory=tuple)
    quick_actions: tuple[QuickAction, ...] = field(default_factory=tuple)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

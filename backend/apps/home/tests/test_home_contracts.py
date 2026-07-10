from datetime import UTC, date, datetime

import pytest

from apps.home.contracts import (
    FocusCard,
    GoalsCard,
    GreetingCard,
    HomeDashboard,
    QuickAction,
    TimelineItem,
    TodayCard,
)


def test_home_dashboard_contract_can_be_created():
    dashboard = HomeDashboard(
        greeting=GreetingCard(
            message="Доброе утро, Олег",
            date=date(2026, 7, 10),
            weekday="Пятница",
        ),
        focus=FocusCard(),
        today=TodayCard(),
        goals=GoalsCard(
            active=3,
            completed=12,
            completion_rate=80,
        ),
        timeline=(
            TimelineItem(
                title="Создана цель",
                description="Набрать 75 кг",
                event_type="goal.created",
                occurred_at=datetime(
                    2026,
                    7,
                    10,
                    9,
                    20,
                    tzinfo=UTC,
                ),
            ),
        ),
        quick_actions=(
            QuickAction(
                type="task",
                label="Новая задача",
            ),
            QuickAction(
                type="goal",
                label="Новая цель",
            ),
        ),
    )

    assert dashboard.greeting.message == "Доброе утро, Олег"
    assert dashboard.focus.title is None
    assert dashboard.today.tasks == 0
    assert dashboard.goals.active == 3
    assert dashboard.timeline[0].event_type == "goal.created"
    assert dashboard.quick_actions[0].type == "task"


def test_home_dashboard_to_dict_returns_nested_contract_data():
    dashboard = HomeDashboard(
        greeting=GreetingCard(
            message="Доброе утро, Олег",
            date=date(2026, 7, 10),
            weekday="Пятница",
        ),
        focus=FocusCard(),
        today=TodayCard(),
        goals=GoalsCard(),
    )

    data = dashboard.to_dict()

    assert data["greeting"] == {
        "message": "Доброе утро, Олег",
        "date": date(2026, 7, 10),
        "weekday": "Пятница",
    }
    assert data["focus"] == {
        "title": None,
        "subtitle": None,
    }
    assert data["timeline"] == ()
    assert data["quick_actions"] == ()


@pytest.mark.parametrize(
    ("field_name", "value"),
    [
        ("tasks", -1),
        ("events", -1),
        ("habits", -1),
    ],
)
def test_today_card_rejects_negative_counts(field_name, value):
    values = {
        "tasks": 0,
        "events": 0,
        "habits": 0,
    }
    values[field_name] = value

    with pytest.raises(ValueError):
        TodayCard(**values)


@pytest.mark.parametrize("completion_rate", [-1, 101])
def test_goals_card_rejects_invalid_completion_rate(completion_rate):
    with pytest.raises(ValueError):
        GoalsCard(completion_rate=completion_rate)

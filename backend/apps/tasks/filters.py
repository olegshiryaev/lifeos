import django_filters

from apps.tasks.models import Task


class TaskFilter(django_filters.FilterSet):
    status = django_filters.ChoiceFilter(
        choices=Task.Status.choices,
    )
    priority = django_filters.ChoiceFilter(
        choices=Task.Priority.choices,
    )
    due_date = django_filters.DateFilter()
    goal = django_filters.UUIDFilter(
        field_name="goal__uuid",
    )

    class Meta:
        model = Task
        fields = (
            "status",
            "priority",
            "due_date",
            "goal",
        )

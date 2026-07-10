from collections import defaultdict

from django.utils import timezone
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response

from apps.tasks.api.serializers import (
    TaskReopenSerializer,
    TaskSerializer,
    TaskSummarySerializer,
    TaskTodaySerializer,
    TaskUpcomingSerializer,
)
from apps.tasks.filters import TaskFilter
from apps.tasks.selectors import TaskSelector
from apps.tasks.services import TaskService


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = "uuid"
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_class = TaskFilter
    search_fields = (
        "title",
        "description",
    )
    ordering_fields = (
        "created_at",
        "updated_at",
        "due_date",
        "priority",
        "status",
    )

    def get_queryset(self):
        return TaskSelector.for_user(self.request.user)

    def perform_destroy(self, instance):
        TaskService.delete_task(
            task=instance,
            actor=self.request.user,
        )

    @action(
        detail=False,
        methods=["get"],
        url_path="summary",
    )
    def summary(self, request: Request) -> Response:
        data = TaskSelector.summary_for_user(
            request.user,
            current_date=timezone.localdate(),
        )
        serializer = TaskSummarySerializer(instance=data)
        return Response(serializer.data)

    @action(
        detail=False,
        methods=["get"],
        url_path="today",
    )
    def today(self, request: Request) -> Response:
        current_date = timezone.localdate()

        data = {
            "overdue": TaskSelector.overdue_for_user(
                request.user,
                current_date=current_date,
            ),
            "focus": None,
            "tasks": TaskSelector.today_for_user(
                request.user,
                current_date=current_date,
            ),
            "completed": TaskSelector.completed_today_for_user(
                request.user,
                current_date=current_date,
            ),
        }

        serializer = TaskTodaySerializer(
            instance=data,
            context={"request": request},
        )
        return Response(serializer.data)

    @action(
        detail=False,
        methods=["get"],
        url_path="upcoming",
    )
    def upcoming(self, request: Request) -> Response:
        try:
            days = int(request.query_params.get("days", 14))
        except (TypeError, ValueError):
            days = 14

        days = min(max(days, 1), 90)
        current_date = timezone.localdate()

        grouped_tasks = defaultdict(list)

        for task in TaskSelector.upcoming_for_user(
            request.user,
            current_date=current_date,
            days=days,
        ):
            grouped_tasks[task.due_date].append(task)

        data = {
            "days": [
                {
                    "date": due_date,
                    "tasks": tasks,
                }
                for due_date, tasks in sorted(grouped_tasks.items())
            ]
        }

        serializer = TaskUpcomingSerializer(
            instance=data,
            context={"request": request},
        )
        return Response(serializer.data)

    @action(
        detail=True,
        methods=["post"],
        url_path="complete",
    )
    def complete(
        self,
        request: Request,
        uuid=None,
    ) -> Response:
        task = TaskService.complete_task(
            task=self.get_object(),
            actor=request.user,
        )
        return Response(
            self.get_serializer(task).data,
            status=status.HTTP_200_OK,
        )

    @action(
        detail=True,
        methods=["post"],
        url_path="reopen",
    )
    def reopen(
        self,
        request: Request,
        uuid=None,
    ) -> Response:
        serializer = TaskReopenSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        task = TaskService.reopen_task(
            task=self.get_object(),
            actor=request.user,
            status=serializer.validated_data["status"],
        )

        return Response(
            self.get_serializer(task).data,
            status=status.HTTP_200_OK,
        )

    @action(
        detail=True,
        methods=["post"],
        url_path="move-to-today",
    )
    def move_to_today(
        self,
        request: Request,
        uuid=None,
    ) -> Response:
        task = TaskService.move_to_today(
            task=self.get_object(),
            actor=request.user,
            current_date=timezone.localdate(),
        )

        return Response(
            self.get_serializer(task).data,
            status=status.HTTP_200_OK,
        )

    @action(
        detail=True,
        methods=["post"],
        url_path="move-to-tomorrow",
    )
    def move_to_tomorrow(
        self,
        request: Request,
        uuid=None,
    ) -> Response:
        task = TaskService.move_to_tomorrow(
            task=self.get_object(),
            actor=request.user,
            current_date=timezone.localdate(),
        )

        return Response(
            self.get_serializer(task).data,
            status=status.HTTP_200_OK,
        )

    @action(
        detail=True,
        methods=["post"],
        url_path="cancel",
    )
    def cancel(
        self,
        request: Request,
        uuid=None,
    ) -> Response:
        task = TaskService.cancel_task(
            task=self.get_object(),
            actor=request.user,
        )

        return Response(
            self.get_serializer(task).data,
            status=status.HTTP_200_OK,
        )

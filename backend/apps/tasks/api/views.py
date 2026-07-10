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
        serializer = TaskReopenSerializer(
            data=request.data,
        )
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

from django.utils import timezone
from rest_framework import (
    mixins,
    permissions,
    status,
    viewsets,
)
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.habits.api.serializers import (
    HabitEntrySerializer,
    HabitSerializer,
)
from apps.habits.selectors import HabitSelector
from apps.habits.services import HabitService


class HabitViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet,
):
    serializer_class = HabitSerializer
    permission_classes = (permissions.IsAuthenticated,)
    lookup_field = "uuid"

    def get_queryset(self):
        return HabitSelector.for_user(
            user=self.request.user,
        )

    @action(
        detail=False,
        methods=("get",),
        url_path="today",
    )
    def today(self, request):
        target_date = timezone.localdate()
        queryset = HabitSelector.scheduled_for_date(
            user=request.user,
            target_date=target_date,
        )
        serializer = HabitSerializer(
            queryset,
            many=True,
        )

        habits = serializer.data
        completed_count = sum(1 for habit in habits if habit["completed_today"])

        return Response(
            {
                "date": target_date,
                "total": len(habits),
                "completed": completed_count,
                "remaining": len(habits) - completed_count,
                "completion_rate": (
                    round(
                        completed_count / len(habits) * 100,
                    )
                    if habits
                    else 0
                ),
                "habits": habits,
            },
        )

    @action(
        detail=True,
        methods=("post",),
        url_path="complete",
    )
    def complete(self, request, uuid=None):
        habit = self.get_object()
        entry, created = HabitService.complete_habit(
            habit=habit,
        )
        serializer = HabitEntrySerializer(entry)

        return Response(
            serializer.data,
            status=(status.HTTP_201_CREATED if created else status.HTTP_200_OK),
        )

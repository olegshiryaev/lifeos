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

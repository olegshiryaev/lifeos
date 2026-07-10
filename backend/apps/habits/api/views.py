from rest_framework import mixins, permissions, viewsets

from apps.habits.api.serializers import HabitSerializer
from apps.habits.selectors import HabitSelector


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
        return HabitSelector.for_user(user=self.request.user)

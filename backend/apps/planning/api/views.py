from rest_framework import permissions
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from apps.planning.api.serializers import (
    GoalCreateSerializer,
    GoalSerializer,
    GoalUpdateSerializer,
)
from apps.planning.selectors import GoalSelector
from apps.planning.services import GoalService


class GoalListCreateAPIView(ListCreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return GoalSelector.for_user(self.request.user)

    def get_serializer_class(self):
        if self.request.method == "POST":
            return GoalCreateSerializer
        return GoalSerializer

    def perform_create(self, serializer):
        self.goal = GoalService.create_goal(
            user=self.request.user,
            **serializer.validated_data,
        )

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        response.data = GoalSerializer(self.goal).data
        return response


class GoalDetailAPIView(RetrieveUpdateDestroyAPIView):
    permission_classes = (permissions.IsAuthenticated,)
    lookup_field = "uuid"
    lookup_url_kwarg = "uuid"

    def get_queryset(self):
        return GoalSelector.for_user(self.request.user)

    def get_serializer_class(self):
        if self.request.method in ("PATCH", "PUT"):
            return GoalUpdateSerializer
        return GoalSerializer

    def perform_update(self, serializer):
        self.goal = GoalService.update_goal(
            goal=self.get_object(),
            actor=self.request.user,
            **serializer.validated_data,
        )

    def update(self, request, *args, **kwargs):
        response = super().update(request, *args, **kwargs)
        response.data = GoalSerializer(self.goal).data
        return response

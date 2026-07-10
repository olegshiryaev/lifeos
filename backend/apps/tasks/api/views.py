from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from apps.tasks.api.serializers import TaskSerializer
from apps.tasks.selectors import TaskSelector


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = "uuid"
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

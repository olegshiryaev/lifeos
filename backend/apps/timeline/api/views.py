from rest_framework import permissions
from rest_framework.generics import ListAPIView

from apps.timeline.api.serializers import TimelineEventSerializer
from apps.timeline.selectors import TimelineEventSelector


class TimelineEventListAPIView(ListAPIView):
    serializer_class = TimelineEventSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return TimelineEventSelector.for_user(self.request.user)

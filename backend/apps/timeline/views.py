from rest_framework import permissions
from rest_framework.generics import ListAPIView

from apps.timeline.models import TimelineEvent
from apps.timeline.serializers import TimelineEventSerializer


class TimelineEventListAPIView(ListAPIView):
    serializer_class = TimelineEventSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return TimelineEvent.objects.filter(user=self.request.user)

from django.urls import path

from apps.timeline.views import TimelineEventListAPIView

app_name = "timeline"

urlpatterns = [
    path("timeline/", TimelineEventListAPIView.as_view(), name="timeline-list"),
]

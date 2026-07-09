from django.urls import path

from apps.planning.api.views import GoalDetailAPIView, GoalListCreateAPIView

app_name = "planning"

urlpatterns = [
    path("goals/", GoalListCreateAPIView.as_view(), name="goal-list"),
    path("goals/<uuid:uuid>/", GoalDetailAPIView.as_view(), name="goal-detail"),
]

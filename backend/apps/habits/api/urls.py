from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.habits.api.views import HabitViewSet

app_name = "habits"

router = DefaultRouter()
router.register(
    "",
    HabitViewSet,
    basename="habit",
)

urlpatterns = [
    path(
        "habits/",
        include(router.urls),
    ),
]

from rest_framework.routers import DefaultRouter

from apps.habits.api.views import HabitViewSet

app_name = "habits"
router = DefaultRouter()
router.register("habits", HabitViewSet, basename="habit")
urlpatterns = router.urls

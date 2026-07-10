from django.urls import path

from apps.home.api.views import HomeView

app_name = "home"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
]

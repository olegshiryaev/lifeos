from django.urls import path

from apps.home.api.views import HomeView

app_name = "home"

urlpatterns = [
    path("home/", HomeView.as_view(), name="home"),
]

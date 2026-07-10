from django.urls import path

from apps.users.api.auth_views import LoginView, LogoutView, SessionView
from apps.users.api.views import ProfileAPIView

app_name = "users"

urlpatterns = [
    path("profile/", ProfileAPIView.as_view(), name="profile"),
    path("auth/session/", SessionView.as_view(), name="session"),
    path("auth/login/", LoginView.as_view(), name="login"),
    path("auth/logout/", LogoutView.as_view(), name="logout"),
]

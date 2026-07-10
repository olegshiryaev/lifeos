from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.home.api.serializers import HomeDashboardSerializer
from apps.home.services import HomeService


class HomeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request: Request) -> Response:
        dashboard = HomeService.for_user(request.user)
        serializer = HomeDashboardSerializer(instance=dashboard)
        return Response(serializer.data)

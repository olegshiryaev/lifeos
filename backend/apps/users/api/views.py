from rest_framework import permissions
from rest_framework.generics import RetrieveUpdateAPIView

from apps.users.api.serializers import ProfileSerializer
from apps.users.models import Profile


class ProfileAPIView(RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_object(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return profile

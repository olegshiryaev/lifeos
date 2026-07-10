from rest_framework import serializers

from apps.home.contracts import HomeDashboard


class HomeDashboardSerializer(serializers.Serializer):
    def to_representation(self, instance: HomeDashboard):
        return instance.to_dict()

from rest_framework import serializers

from apps.timeline.models import TimelineEvent


class TimelineEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimelineEvent
        fields = (
            "uuid",
            "event_type",
            "title",
            "description",
            "payload",
            "occurred_at",
            "created_at",
        )
        read_only_fields = fields

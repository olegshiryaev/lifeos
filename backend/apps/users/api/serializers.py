from rest_framework import serializers

from apps.users.models import Profile, User


class UserSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(
        source="get_full_name",
        read_only=True,
    )

    class Meta:
        model = User
        fields = (
            "uuid",
            "username",
            "email",
            "first_name",
            "last_name",
            "full_name",
        )
        read_only_fields = (
            "uuid",
            "username",
            "email",
            "full_name",
        )


class ProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Profile
        fields = (
            "uuid",
            "user",
            "display_name",
            "timezone",
            "language",
            "measurement_system",
            "birth_date",
            "height_cm",
            "created_at",
            "updated_at",
        )
        read_only_fields = (
            "uuid",
            "user",
            "created_at",
            "updated_at",
        )

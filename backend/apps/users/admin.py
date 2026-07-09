from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from apps.users.models import Profile, User


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    extra = 0
    readonly_fields = (
        "uuid",
        "created_at",
        "updated_at",
    )


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "is_staff",
        "is_active",
        "date_joined",
    )
    list_filter = (
        "is_staff",
        "is_superuser",
        "is_active",
        "groups",
    )
    search_fields = (
        "username",
        "email",
        "first_name",
        "last_name",
    )
    ordering = ("-date_joined",)
    inlines = (ProfileInline,)

    readonly_fields = (
        "uuid",
        "created_at",
        "updated_at",
        "last_login",
        "date_joined",
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            "LifeOS",
            {
                "fields": (
                    "uuid",
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "display_name",
        "timezone",
        "language",
        "measurement_system",
        "height_cm",
    )
    list_filter = (
        "language",
        "measurement_system",
        "timezone",
    )
    search_fields = (
        "user__username",
        "user__email",
        "display_name",
    )
    readonly_fields = (
        "uuid",
        "created_at",
        "updated_at",
    )

from django.contrib import admin

from apps.planning.models import Goal


@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "user",
        "category",
        "status",
        "deadline",
        "completed_at",
        "created_at",
    )
    list_filter = (
        "category",
        "status",
        "deadline",
    )
    search_fields = (
        "title",
        "description",
        "user__username",
        "user__email",
    )
    readonly_fields = (
        "uuid",
        "created_at",
        "updated_at",
        "completed_at",
    )

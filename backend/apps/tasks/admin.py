from django.contrib import admin

from apps.tasks.models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "user",
        "status",
        "priority",
        "due_date",
        "completed_at",
        "created_at",
    )
    list_filter = (
        "status",
        "priority",
        "due_date",
    )
    search_fields = (
        "title",
        "description",
        "user__email",
        "user__username",
    )
    autocomplete_fields = (
        "user",
        "goal",
    )
    readonly_fields = (
        "uuid",
        "created_at",
        "updated_at",
        "completed_at",
    )

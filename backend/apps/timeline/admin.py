from django.contrib import admin

from apps.timeline.models import TimelineEvent


@admin.register(TimelineEvent)
class TimelineEventAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "event_type",
        "user",
        "actor",
        "occurred_at",
    )
    list_filter = (
        "event_type",
        "occurred_at",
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
    )
    ordering = ("-occurred_at",)

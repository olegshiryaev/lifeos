from django.contrib import admin

from apps.habits.models import Habit, HabitEntry


@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "user",
        "habit_type",
        "schedule_type",
        "is_active",
        "created_at",
    )
    list_filter = (
        "habit_type",
        "schedule_type",
        "is_active",
    )
    search_fields = (
        "title",
        "description",
        "user__email",
    )
    readonly_fields = (
        "uuid",
        "created_at",
        "updated_at",
    )


@admin.register(HabitEntry)
class HabitEntryAdmin(admin.ModelAdmin):
    list_display = (
        "habit",
        "date",
        "completed",
        "completed_at",
    )
    list_filter = (
        "completed",
        "date",
    )
    search_fields = (
        "habit__title",
        "habit__user__email",
    )
    readonly_fields = (
        "uuid",
        "created_at",
        "updated_at",
    )

from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver

from apps.timeline.models import TimelineEvent
from apps.timeline.services import TimelineService
from apps.users.models import Profile


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.get_or_create(user=instance)


@receiver(post_save, sender=Profile)
def record_profile_event(sender, instance, created, **kwargs):
    if created:
        TimelineService.record(
            user=instance.user,
            actor=instance.user,
            event_type=TimelineEvent.EventType.PROFILE_CREATED,
            title="Профиль создан",
            payload={
                "profile_uuid": str(instance.uuid),
            },
        )

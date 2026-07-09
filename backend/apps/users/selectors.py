from django.contrib.auth import get_user_model
from django.db.models import QuerySet

User = get_user_model()


def user_list() -> QuerySet:
    return User.objects.all()


def user_get_by_id(user_id: int):
    return User.objects.filter(id=user_id).first()


def user_get_by_email(email: str):
    return User.objects.filter(email=email).first()

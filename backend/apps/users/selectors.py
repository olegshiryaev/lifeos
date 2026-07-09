from django.contrib.auth import get_user_model
from django.db.models import QuerySet

User = get_user_model()


class UserSelector:
    @staticmethod
    def all() -> QuerySet[User]:
        return User.objects.all().order_by("id")

    @staticmethod
    def by_id(user_id: int) -> User | None:
        return User.objects.filter(id=user_id).first()

    @staticmethod
    def by_email(email: str) -> User | None:
        return User.objects.filter(email=email).first()

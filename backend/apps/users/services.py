from typing import Any

from django.contrib.auth import get_user_model
from django.db import transaction

User = get_user_model()


@transaction.atomic
def user_update_profile(*, user: User, **data: Any) -> User:
    for field, value in data.items():
        setattr(user, field, value)

    user.save()
    return user

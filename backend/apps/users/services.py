from django.contrib.auth import get_user_model

User = get_user_model()


def user_update_profile(*, user: User, **data) -> User:
    for field, value in data.items():
        setattr(user, field, value)

    user.save()
    return user

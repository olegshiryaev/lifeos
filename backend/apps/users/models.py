from django.contrib.auth.models import AbstractUser
from django.db import models

from common.db.models import BaseModel


class User(AbstractUser, BaseModel):
    email = models.EmailField(
        unique=True,
        verbose_name="Email",
    )

    first_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Имя",
    )

    last_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Фамилия",
    )

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        ordering = ["-date_joined"]

    def __str__(self) -> str:
        return self.get_full_name() or self.username or self.email

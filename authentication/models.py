from django.db import models

from django.contrib.auth.models import AbstractUser

class RoleChoices(models.TextChoices) :

    ADMIN = 'admin','admin'

    USER = 'user','user'

class User(AbstractUser) :

    role = models.CharField(max_length=15,choices=RoleChoices.choices,default='user')

    class Meta :

        verbose_name = 'Users'

        verbose_name_plural = 'Users'

    def __str__(self) :

        return self.role


from django.contrib.auth.models import AbstractUser
from django.db.models.functions import Lower
from django.db import models

class User(AbstractUser):
    email = models.EmailField(blank=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                Lower("email"),
                name="unique_user_email_ci",
            )
        ]
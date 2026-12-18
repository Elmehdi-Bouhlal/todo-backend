from typing import ClassVar

from django.db import models


class List(models.Model):
    objects: ClassVar[models.Manager["List"]] = models.Manager()

    label = models.CharField(max_length=200)
    color = models.CharField(
        max_length=7,
        default="#ffffff"
    )

    def __str__(self):
        return self.label

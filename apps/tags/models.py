from typing import ClassVar

from django.db import models


class Tag(models.Model):
    objects: ClassVar[models.Manager["Tag"]] = models.Manager()

    label = models.CharField(max_length=200)

    def __str__(self):
        return self.label

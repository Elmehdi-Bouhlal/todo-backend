from django.db import models


class List(models.Model):
    label = models.CharField(max_length=200)
    color = models.CharField(
        max_length=7,
        default="#ffffff"
    )

    def __str__(self):
        return self.label

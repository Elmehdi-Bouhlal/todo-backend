from django.conf import settings
from django.db import models

from apps.lists.models import List


class Task(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tasks"
    )

    list = models.ForeignKey(
        List,
        on_delete=models.CASCADE,
        related_name="tasks",
        null=True,
        blank=True
    )

    tags = models.ManyToManyField(
        "tags.Tag",
        related_name="tasks",
        db_table="task_tags",
        blank=True
    )

    title = models.CharField(max_length=200)
    is_completed = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    favorite = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField(
        null=True,
        blank=True,
        default=None
    )

    def __str__(self):
        return self.title

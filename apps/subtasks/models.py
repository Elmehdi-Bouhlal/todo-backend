from django.db import models

from apps.tasks.models import Task


class Subtask(models.Model):
    task= models.ForeignKey(
       Task,
       on_delete=models.CASCADE,
       related_name="subtasks"
    )
    title= models.CharField(max_length=200)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

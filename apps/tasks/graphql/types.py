import strawberry_django
from strawberry import auto

from apps.tasks.models import Task


@strawberry_django.type(Task)
class TaskType:
    id: auto
    title: auto
    is_completed: auto
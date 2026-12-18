import strawberry_django
from strawberry import auto

from apps.subtasks.models import Subtask


@strawberry_django.type(Subtask)
class SubtaskType:
    id: auto
    title: auto
    is_completed: auto
    created_at: auto

import strawberry_django
from strawberry import auto

from apps.lists.models import List
from apps.tasks.graphql.types import TaskType


@strawberry_django.type(List)
class ListType:
    id: auto
    label: auto
    color: auto

    tasks: list[TaskType] = strawberry_django.field(
        pagination=True
    )

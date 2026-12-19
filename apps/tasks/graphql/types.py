from typing import TYPE_CHECKING, Annotated

import strawberry
import strawberry_django
from strawberry import auto

from apps.subtasks.graphql.types import SubtaskType
from apps.tags.graphql.type import TagType
from apps.tasks.models import Task

if TYPE_CHECKING:
    from apps.lists.graphql.types import ListType


@strawberry_django.type(Task)
class TaskType:
    id: auto
    title: auto
    is_completed: auto
    description: auto
    due_date: auto
    favorite: auto
    created_at: auto
    list: Annotated["ListType", strawberry.lazy("apps.lists.graphql.types")] | None
    tags: list[TagType] = strawberry_django.field()
    subtasks: list[SubtaskType] = strawberry_django.field()

    @classmethod
    def get_queryset(cls, queryset, info):
        user = info.context.request.user
        if not user.is_authenticated:
            return queryset.none()

        return queryset.filter(owner=user)

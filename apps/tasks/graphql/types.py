import strawberry_django
from strawberry import auto

from apps.tags.CraftQL.type import TagType
from apps.tasks.models import Task


@strawberry_django.type(Task)
class TaskType:
    id: auto
    title: auto
    is_completed: auto
    description: auto
    due_date: auto
    favorite: auto
    tags: list[TagType] = strawberry_django.field()

    @classmethod
    def get_queryset(cls, queryset, info):
        user = info.context.request.user
        if not user.is_authenticated:
            return queryset.none()

        return queryset.filter(owner=user)

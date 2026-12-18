import strawberry
import strawberry_django
from strawberry_django.permissions import IsAuthenticated

from apps.tasks.selectors import get_tasks_for_user

from .types import TaskType


@strawberry.type
class TaskQueries:

    @strawberry_django.field(
        extensions=[
            IsAuthenticated(fail_silently=False)
        ]
    )

    def my_tasks(
        self,
        info: strawberry.Info,
    ) -> list[TaskType]:
        return list(
            get_tasks_for_user(
                user=info.context.request.user
            )
        )

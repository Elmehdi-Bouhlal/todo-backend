import strawberry
import strawberry_django
from django.db.models import QuerySet
from strawberry_django.permissions import IsAuthenticated

from apps.tasks.models import Task
from apps.tasks.selectors import get_task_for_user, get_tasks_for_user

from .types import TaskType


@strawberry.type
class TaskQueries:

    @strawberry_django.field(
        graphql_type=list[TaskType],
        extensions=[
            IsAuthenticated(fail_silently=False)
        ]
    )
    def my_tasks(
        self,
        info: strawberry.Info,
    ) -> QuerySet[Task]:
        return get_tasks_for_user(user=info.context.request.user)

    @strawberry_django.field(
        graphql_type=TaskType,
        extensions=[IsAuthenticated(fail_silently=False)],
    )
    def task_detail(self, info: strawberry.Info, task_id: int) -> Task:
        return get_task_for_user(user=info.context.request.user, task_id=task_id)

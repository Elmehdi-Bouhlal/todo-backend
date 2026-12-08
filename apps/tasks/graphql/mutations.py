import strawberry

from apps.tasks.services import create_task, delete_task
from apps.graphql.decorators import authenticated_mutation
from apps.tasks.graphql.types import TaskType

@strawberry.type
class TaskMutations:

    @authenticated_mutation
    def create_task(
            self,
            info: strawberry.Info,
            title: str,
            is_completed: bool,
    ) -> TaskType:

        user = info.context.request.user
        return create_task(
            user=user,
            title=title,
            is_completed=is_completed
        )


    @authenticated_mutation
    def delete_task(
            self,
            info: strawberry.Info,
            task_id: int,
    ) -> bool:

        user = info.context.request.user
        return delete_task(
            user=user,
            task_id=task_id,
        )
from datetime import datetime
from typing import cast

import strawberry

from apps.graphql.decorators import authenticated_mutation
from apps.tasks.graphql.inputs import UpdateTaskInput
from apps.tasks.graphql.types import TaskType
from apps.tasks.services import TaskChanges, create_task, delete_task, update_task


@strawberry.type
class TaskMutations:

    @authenticated_mutation
    def create_task(
            self,
            info: strawberry.Info,
            title: str,
            is_completed: bool = False,
            description: str = "",
            due_date: datetime | None = None,
            favorite: bool = False,
            list_id: int | None = None,
            tag_ids: list[int] | None = None,
    ) -> TaskType:

        user = info.context.request.user
        task = create_task(
            user=user,
            title=title,
            is_completed=is_completed,
            description=description,
            due_date=due_date,
            favorite=favorite,
            list_id=list_id,
            tag_ids=tag_ids,
        )

        return cast(TaskType, task)

    @authenticated_mutation
    def update_task(
        self, info: strawberry.Info, task_id: int, changes: UpdateTaskInput
    ) -> TaskType:
        supplied_fields = {
            name: field.value for name, field in vars(changes).items() if field is not None
        }
        task = update_task(
            user=info.context.request.user,
            task_id=task_id,
            changes=cast(TaskChanges, supplied_fields),
        )
        return cast(TaskType, task)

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

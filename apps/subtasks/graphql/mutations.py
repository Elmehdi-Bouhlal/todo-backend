from typing import cast

import strawberry

from apps.graphql.decorators import authenticated_mutation
from apps.subtasks.services import create_subtask
from apps.tasks.graphql.types import TaskType


@strawberry.type
class SubtaskMutations:
    @authenticated_mutation
    def create_subtask(
        self,
        info: strawberry.Info,
        task_id: int,
        title: str,
        is_completed: bool = False,
    ) -> TaskType:
        task = create_subtask(
            user=info.context.request.user,
            task_id=task_id,
            title=title,
            is_completed=is_completed,
        )
        return cast(TaskType, task)

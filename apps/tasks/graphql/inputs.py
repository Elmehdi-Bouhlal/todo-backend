from datetime import datetime

import strawberry


@strawberry.input
class UpdateTaskInput:
    title: strawberry.Maybe[str]
    is_completed: strawberry.Maybe[bool]
    description: strawberry.Maybe[str]
    due_date: strawberry.Maybe[datetime | None]
    favorite: strawberry.Maybe[bool]
    list_id: strawberry.Maybe[int | None]
    tag_ids: strawberry.Maybe[list[int]]

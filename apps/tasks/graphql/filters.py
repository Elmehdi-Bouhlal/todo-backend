from datetime import date

import strawberry
import strawberry_django
from django.db.models import Q

from apps.tasks.models import Task
from apps.tasks.selectors import task_created_date_filter


@strawberry.input(description="Inclusive task creation dates. The input name is retained for compatibility.")
class TaskDueDateRange:
    from_date: date | None = None
    to_date: date | None = None


@strawberry_django.filter_type(Task)
class TaskFilters:
    @strawberry_django.filter_field
    def due_date_range(self, value: TaskDueDateRange, prefix: str) -> Q:
        return task_created_date_filter(
            from_date=value.from_date,
            to_date=value.to_date,
            prefix=prefix,
        )

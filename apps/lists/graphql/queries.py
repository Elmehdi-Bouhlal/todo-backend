import strawberry
import strawberry_django
from django.db.models import QuerySet
from strawberry_django.permissions import IsAuthenticated

from apps.lists.models import List
from apps.lists.selectors import get_lists
from apps.tasks.graphql.filters import TaskDueDateRange

from .types import ListType


@strawberry.type
class ListQueries:
    @strawberry_django.field(
        graphql_type=list[ListType],
        extensions=[
            IsAuthenticated(fail_silently=False)
        ]
    )
    def lists(
        self, info: strawberry.Info, due_date_range: TaskDueDateRange | None = None
    ) -> QuerySet[List]:
        return get_lists(
            user=info.context.request.user,
            from_date=due_date_range.from_date if due_date_range else None,
            to_date=due_date_range.to_date if due_date_range else None,
        )

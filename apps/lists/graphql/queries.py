import strawberry
import strawberry_django
from strawberry_django.permissions import IsAuthenticated

from apps.lists.selectors import get_lists

from .types import ListType


@strawberry.type
class ListQueries:
    @strawberry_django.field(
        extensions=[
            IsAuthenticated(fail_silently=False)
        ]
    )
    def lists(self) -> list[ListType]:
        return get_lists()

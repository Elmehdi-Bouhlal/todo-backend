import strawberry
import strawberry_django

from strawberry_django.permissions import IsAuthenticated
from .types import UserType


@strawberry.type
class UserQueries:

    @strawberry_django.field(
        extensions=[
            IsAuthenticated(fail_silently=False)
        ]
    )
    def me(self, info: strawberry.Info) -> UserType:
        return info.context.request.user

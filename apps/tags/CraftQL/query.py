import strawberry
import strawberry_django
from django.db.models import QuerySet
from strawberry_django.permissions import IsAuthenticated

from apps.tags.models import Tag
from apps.tags.selectors import get_tags_for_user

from .type import TagType


@strawberry.type
class TagQueries:
    @strawberry_django.field(
        graphql_type=list[TagType],
        extensions=[IsAuthenticated(fail_silently=False)],
    )
    def my_tags(self, info: strawberry.Info) -> QuerySet[Tag]:
        return get_tags_for_user(user=info.context.request.user)

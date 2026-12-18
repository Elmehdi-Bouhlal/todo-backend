from typing import cast

import strawberry

from apps.graphql.decorators import authenticated_mutation
from apps.lists.graphql.types import ListType
from apps.lists.services import create_list


@strawberry.type
class ListMutations:
    @authenticated_mutation
    def create_list(self, label: str, color: str | None = None) -> ListType:
        task_list = create_list(label=label, color=color)
        return cast(ListType, task_list)

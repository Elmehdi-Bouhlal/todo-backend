from typing import cast

import strawberry

from apps.graphql.decorators import authenticated_mutation
from apps.tags.services import create_tag, link_tag_to_task

from .type import TagType


@strawberry.type
class TagMutations:
    @authenticated_mutation
    def create_tag(self, label: str) -> TagType:
        return cast(TagType, create_tag(label=label))

    @authenticated_mutation
    def link_tag_to_task(
        self, info: strawberry.Info, task_id: int, tag_id: int
    ) -> TagType:
        tag = link_tag_to_task(
            user=info.context.request.user,
            task_id=task_id,
            tag_id=tag_id,
        )
        return cast(TagType, tag)

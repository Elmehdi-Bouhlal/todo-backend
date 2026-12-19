from collections.abc import Sequence
from contextlib import AbstractContextManager
from datetime import datetime
from typing import TypedDict, cast

from django.core.exceptions import ValidationError
from django.db import transaction

from apps.tags.models import Tag
from apps.tasks.models import Task
from apps.tasks.selectors import get_task_for_user


class TaskChanges(TypedDict, total=False):
    title: str
    is_completed: bool
    description: str
    due_date: datetime | None
    favorite: bool
    list_id: int | None
    tag_ids: Sequence[int]


def _get_tags_by_ids(tag_ids: Sequence[int]) -> dict[int, Tag]:
    tags = Tag.objects.in_bulk(tag_ids)
    if set(tag_ids).difference(tags):
        raise ValidationError({"tag_ids": ["One or more tags do not exist."]})
    return tags


def create_task(
    *,
    user,
    title: str,
    is_completed: bool = False,
    description: str = "",
    due_date: datetime | None = None,
    favorite: bool = False,
    list_id: int | None = None,
    tag_ids: Sequence[int] | None = None,
) -> Task:
    task = Task(
        owner=user,
        title=title.strip(),
        is_completed=is_completed,
        description=description,
        due_date=due_date,
        favorite=favorite,
        list_id=list_id,
    )

    # Django's no-argument atomic() returns a context manager at runtime.
    with cast(AbstractContextManager[None], transaction.atomic()):
        task.full_clean()
        tags = _get_tags_by_ids(tag_ids) if tag_ids else {}

        task.save()
        if tags:
            task.tags.set(tags.values())

    return task


def update_task(*, user, task_id: int, changes: TaskChanges) -> Task:
    fields = changes.copy()
    tag_ids = fields.pop("tag_ids", None)
    if "title" in fields:
        fields["title"] = fields["title"].strip()

    with cast(AbstractContextManager[None], transaction.atomic()):
        task = get_task_for_user(user=user, task_id=task_id, for_update=True)
        if fields:
            for name, value in fields.items():
                setattr(task, name, value)
            task.full_clean()
            task.save(update_fields=fields.keys())

        if tag_ids is not None:
            task.tags.set(_get_tags_by_ids(tag_ids).values())

    return task


def delete_task(*, user, task_id: int) -> bool:
    task = Task.objects.get(
        pk=task_id,
        owner=user,
    )

    task.delete()

    return True

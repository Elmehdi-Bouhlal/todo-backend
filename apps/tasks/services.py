from collections.abc import Sequence
from datetime import datetime

from django.core.exceptions import ValidationError
from django.db import transaction

from apps.tags.models import Tag
from apps.tasks.models import Task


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

    with transaction.atomic():
        task.full_clean()
        tags = Tag.objects.in_bulk(tag_ids) if tag_ids else {}
        if tag_ids and set(tag_ids).difference(tags):
            raise ValidationError({"tag_ids": ["One or more tags do not exist."]})

        task.save()
        if tags:
            task.tags.set(tags.values())

    return task


def delete_task(*, user, task_id: int) -> bool:
    task = Task.objects.get(
        pk=task_id,
        owner=user,
    )

    task.delete()

    return True

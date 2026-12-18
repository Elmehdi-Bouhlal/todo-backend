from django.core.exceptions import ValidationError

from apps.tags.models import Tag
from apps.tasks.models import Task
from apps.tasks.selectors import get_tasks_for_user


def create_tag(*, label: str) -> Tag:
    tag = Tag(label=label.strip())
    tag.full_clean()
    tag.save()
    return tag


def link_tag_to_task(*, user, task_id: int, tag_id: int) -> Tag:
    try:
        task = get_tasks_for_user(user=user).get(pk=task_id)
    except Task.DoesNotExist as error:
        raise ValidationError({"task_id": ["Task not found."]}) from error

    try:
        tag = Tag.objects.get(pk=tag_id)
    except Tag.DoesNotExist as error:
        raise ValidationError({"tag_id": ["Tag not found."]}) from error

    task.tags.add(tag)
    return tag

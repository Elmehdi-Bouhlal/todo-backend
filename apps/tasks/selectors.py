from datetime import date

from django.core.exceptions import ValidationError
from django.db.models import Q

from apps.tasks.models import Task


def task_created_date_filter(
    *, from_date: date | None, to_date: date | None, prefix: str = ""
) -> Q:
    if from_date is not None and to_date is not None and from_date > to_date:
        raise ValidationError("The start date must be on or before the end date.")

    filters = {}
    if from_date is not None:
        filters[f"{prefix}created_at__date__gte"] = from_date
    if to_date is not None:
        filters[f"{prefix}created_at__date__lte"] = to_date
    return Q(**filters)


def get_tasks_for_user(*, user):
    if not user.is_authenticated:
        return Task.objects.none()

    return Task.objects.filter(
        owner=user
    ).order_by("-created_at")


def get_task_for_user(*, user, task_id: int, for_update: bool = False) -> Task:
    tasks = get_tasks_for_user(user=user)
    if for_update:
        tasks = tasks.select_for_update()

    try:
        return tasks.get(pk=task_id)
    except Task.DoesNotExist as error:
        raise ValidationError({"task_id": ["Task not found."]}) from error

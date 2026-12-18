from django.core.exceptions import ValidationError

from apps.tasks.models import Task


def get_tasks_for_user(*, user):
    if not user.is_authenticated:
        return Task.objects.none()

    return Task.objects.filter(
        owner=user
    ).order_by("-created_at")


def get_task_for_user(*, user, task_id: int) -> Task:
    try:
        return get_tasks_for_user(user=user).get(pk=task_id)
    except Task.DoesNotExist as error:
        raise ValidationError({"task_id": ["Task not found."]}) from error

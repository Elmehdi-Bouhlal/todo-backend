from apps.tasks.models import Task


def get_tasks_for_user(*, user):
    if not user.is_authenticated:
        return Task.objects.none()

    return Task.objects.filter(
        owner=user
    ).order_by("-created_at")

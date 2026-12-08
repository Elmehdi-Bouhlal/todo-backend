from apps.tasks.models import Task

def create_task(*, user, title: str, is_completed: bool) -> Task:
    task = Task(
        owner=user,
        title=title.strip(),
        is_completed=is_completed,
    )

    task.full_clean()
    task.save()

    return task


def delete_task(*, user, task_id: int) -> bool:
    task = Task.objects.get(
        pk=task_id,
        owner=user,
    )

    task.delete()

    return True

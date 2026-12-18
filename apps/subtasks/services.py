from apps.subtasks.models import Subtask
from apps.tasks.models import Task
from apps.tasks.selectors import get_task_for_user


def create_subtask(*, user, task_id: int, title: str, is_completed: bool = False) -> Task:
    task = get_task_for_user(user=user, task_id=task_id)
    subtask = Subtask(task=task, title=title.strip(), is_completed=is_completed)
    subtask.full_clean()
    subtask.save()
    return task

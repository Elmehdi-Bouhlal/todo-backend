from apps.lists.models import List


def create_list(*, label: str, color: str | None = None) -> List:
    task_list = List(label=label.strip())
    if color is not None:
        task_list.color = color.strip()

    task_list.full_clean()
    task_list.save()
    return task_list

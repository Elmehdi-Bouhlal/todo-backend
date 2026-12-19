from datetime import date

from django.db.models import Exists, OuterRef, QuerySet

from apps.lists.models import List
from apps.tasks.selectors import get_tasks_for_user, task_created_date_filter


def get_lists(
    *, user, from_date: date | None = None, to_date: date | None = None
) -> QuerySet[List]:
    lists = List.objects.all()
    if from_date is None and to_date is None:
        return lists

    matching_tasks = get_tasks_for_user(user=user).filter(
        task_created_date_filter(from_date=from_date, to_date=to_date),
        list_id=OuterRef("pk"),
    )
    return lists.filter(Exists(matching_tasks))

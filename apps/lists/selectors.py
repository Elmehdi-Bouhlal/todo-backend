from django.db.models import QuerySet

from apps.lists.models import List


def get_lists() -> QuerySet[List]:
    return List.objects.all()

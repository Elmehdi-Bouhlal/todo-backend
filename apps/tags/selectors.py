from django.db.models import QuerySet

from apps.tags.models import Tag


def get_tags_for_user(*, user) -> QuerySet[Tag]:
    if not user.is_authenticated:
        return Tag.objects.none()

    return Tag.objects.filter(tasks__owner=user).distinct().order_by("label", "pk")

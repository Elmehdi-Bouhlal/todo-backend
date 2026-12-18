import strawberry_django
from strawberry import auto

from apps.tags.models import Tag


@strawberry_django.type(Tag)
class TagType:
    id: auto
    label: auto

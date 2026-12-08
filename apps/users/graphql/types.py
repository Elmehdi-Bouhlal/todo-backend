from strawberry import auto
import strawberry_django

from apps.users.models import User


@strawberry_django.type(User)
class UserType:
    id: auto
    username: auto
    email: str

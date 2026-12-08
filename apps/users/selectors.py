from apps.users.models import User


def get_user(*, user):
    return User.objects.filter()
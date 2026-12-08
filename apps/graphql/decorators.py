import strawberry_django
from strawberry_django.permissions import IsAuthenticated


def authenticated_mutation(func):
    return strawberry_django.mutation(
        extensions=[
            IsAuthenticated(fail_silently=False)
        ]
    )(func)
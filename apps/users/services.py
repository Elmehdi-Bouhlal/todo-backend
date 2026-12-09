from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from apps.users.models import User

def update_user_profile(
        *,
        user,
        name : str,
        email : str
) -> bool:
    get_user = User.objects.get(pk=user.id)
    get_user.name = name
    get_user.email = email
    get_user.save()

    return True

def register_user_profile(
        *,
        request,
        username: str,
        email: str,
        password: str,
) -> User:

    user = User(
        username=username.strip(),
        email=email.strip(),
    )

    if not user.email:
        raise ValidationError({
            "email": ["Email is required."]
        })

    user.full_clean(exclude=["password"])
    validate_password(password, user=user)
    user.set_password(password)
    user.save()

    authenticated_user = authenticate(
        request,
        username=user.username,
        password=password,
    )
    if authenticated_user is None:
        raise ValidationError("Unable to log in after registration.")

    login(request, authenticated_user)

    return authenticated_user


def login_user(
        *,
        request,
        email: str,
        password: str,
) -> User:
    try:
        user = User.objects.get(email__iexact=email.strip())
    except User.DoesNotExist:
        raise ValidationError("Invalid email or password.")

    authenticated_user = authenticate(
        request,
        username=user.username,
        password=password,
    )

    if authenticated_user is None:
        raise ValidationError("Invalid email or password.")

    login(request, authenticated_user)

    return authenticated_user

def logout_user(
    request
) -> bool :
    logout(request)
    return True

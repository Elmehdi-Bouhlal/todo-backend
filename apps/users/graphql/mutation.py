import strawberry
import strawberry_django
from apps.users.graphql.types import UserType

from apps.users.services import login_user, logout_user, register_user_profile, update_user_profile
from apps.graphql.decorators import authenticated_mutation
from apps.users.graphql.inputs import LoginInput, RegistrationInput

@strawberry.type
class UserMutation:

    @authenticated_mutation
    def update_me(
            self,
            info: strawberry.Info,
            name: str,
            email: str
    ) -> bool:
        user = info.context.request.user
        return update_user_profile(
            user=user,
            name=name,
            email=email
        )

    @strawberry_django.mutation
    def register(
            self,
            info: strawberry.Info,
            input_rg: RegistrationInput
    ) -> UserType:
        return register_user_profile(
            request=info.context.request,
            username=input_rg.username,
            email=input_rg.email,
            password=input_rg.password
        )

    @strawberry_django.mutation
    def login(
            self,
            info: strawberry.Info,
            input_login: LoginInput
    ) -> UserType:
        return login_user(
            request=info.context.request,
            email=input_login.email,
            password=input_login.password
        )

    @strawberry_django.mutation
    def logout(
            self,
            info: strawberry.Info,
    ) -> bool :
        return logout_user(
            info.context.request
        )

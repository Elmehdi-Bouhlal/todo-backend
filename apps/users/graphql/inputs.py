import strawberry


@strawberry.input
class RegistrationInput:
    username: str
    email: str
    password: str


@strawberry.input
class LoginInput:
    email: str
    password: str
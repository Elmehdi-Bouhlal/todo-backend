from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from django.views.decorators.csrf import ensure_csrf_cookie
from strawberry.django.views import GraphQLView

from .schema import schema
from .views import csrf_token

urlpatterns = [
    path("csrf/", csrf_token, name="csrf"),

    path("admin/", admin.site.urls),

    path("accounts/", include("allauth.urls")),
    path("_allauth/", include("allauth.headless.urls")),

    path(
        "graphql/",
        ensure_csrf_cookie(
            GraphQLView.as_view(
                schema=schema,
                graphql_ide="graphiql" if settings.DEBUG else None,
            )
        ),
    ),
]

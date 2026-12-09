from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_GET


@require_GET
@never_cache
@ensure_csrf_cookie
def csrf_token(request):
    return JsonResponse({
        "success": True,
        "csrfToken": get_token(request),
    })


def csrf_failure(request, reason=""):
    return JsonResponse(
        {
            "code": "CSRF_FAILED",
            "message": "CSRF verification failed.",
        },
        status=403,
    )

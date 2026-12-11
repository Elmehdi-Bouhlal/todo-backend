
from pathlib import Path

import environ

# ============================================================
# BASE DIRECTORY & ENVIRONMENT
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

env = environ.Env()
environ.Env.read_env(BASE_DIR / ".env")

FRONT_END = env.str("FRONT_END").rstrip("/")


# ============================================================
# SECURITY
# ============================================================

SECRET_KEY = env("SECRET_KEY")

DEBUG = env.bool("DEBUG", default=False)

ALLOWED_HOSTS = env.list(
    "ALLOWED_HOSTS",
    default=[],
)


# ============================================================
# APPLICATIONS
# ============================================================

INSTALLED_APPS = [
    # Django
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Local applications
    "apps.users.apps.UsersConfig",
    "apps.tasks.apps.TasksConfig",
    "apps.lists.apps.ListsConfig",
    "apps.subtasks.apps.SubtasksConfig",
    "apps.tags.apps.TagsConfig",

    # Third-party
    "strawberry_django",
    "corsheaders",

    # Authentication
    "allauth",
    "allauth.account",
    "allauth.socialaccount",
    "allauth.socialaccount.providers.google",
    "allauth.headless",
]


# ============================================================
# MIDDLEWARE
# ============================================================

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "allauth.account.middleware.AccountMiddleware",
]


# ============================================================
# URLS & APPLICATION
# ============================================================

ROOT_URLCONF = "main.urls"

WSGI_APPLICATION = "main.wsgi.application"

FORCE_SCRIPT_NAME = env("BACKEND_PREFIX") or None


# ============================================================
# TEMPLATES
# ============================================================

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]


# ============================================================
# DATABASE
# ============================================================

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": env.str(
            "SQLITE_PATH",
            default=str(BASE_DIR / "db.sqlite3"),
        ),
    }
}


# ============================================================
# DJANGO AUTHENTICATION
# ============================================================

AUTH_USER_MODEL = "users.User"

AUTHENTICATION_BACKENDS = [
    "django.contrib.auth.backends.ModelBackend",
    "allauth.account.auth_backends.AuthenticationBackend",
]

LOGIN_REDIRECT_URL = f"{FRONT_END}/dashboard"


# ============================================================
# PASSWORD VALIDATION
# ============================================================

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "UserAttributeSimilarityValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "MinimumLengthValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "CommonPasswordValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "NumericPasswordValidator"
        ),
    },
]


# ============================================================
# ALLAUTH - TRADITIONAL AUTHENTICATION
# ============================================================

# Login using email and password.
ACCOUNT_LOGIN_METHODS = {"email"}

# Required fields during registration.
ACCOUNT_SIGNUP_FIELDS = [
    "username*",
    "email*",
    "password1*",
]

# Email must be unique.
ACCOUNT_UNIQUE_EMAIL = True

# Prevent login until the email is verified.
ACCOUNT_EMAIL_VERIFICATION = "mandatory"

# Verify email using a code instead of a link.
ACCOUNT_EMAIL_VERIFICATION_BY_CODE_ENABLED = True

# Allow a maximum of one verified email address.
# Changing email requires verification of the new address.
ACCOUNT_CHANGE_EMAIL = True

# Reduce account enumeration.
ACCOUNT_PREVENT_ENUMERATION = True

# Password reset using a verification code.
ACCOUNT_PASSWORD_RESET_BY_CODE_ENABLED = True


# ============================================================
# ALLAUTH - SOCIAL AUTHENTICATION
# ============================================================

# Automatically create new social accounts when possible.
SOCIALACCOUNT_AUTO_SIGNUP = True

# Require POST to initiate social authentication.
SOCIALACCOUNT_LOGIN_ON_GET = False

# Prevent authentication based only on a matching email.
SOCIALACCOUNT_EMAIL_AUTHENTICATION = False

# Prevent automatically linking Google to existing accounts.
SOCIALACCOUNT_EMAIL_AUTHENTICATION_AUTO_CONNECT = False

# Do not store Google access tokens unnecessarily.
SOCIALACCOUNT_STORE_TOKENS = False


# ============================================================
# ALLAUTH - GOOGLE PROVIDER
# ============================================================

SOCIALACCOUNT_PROVIDERS = {
    "google": {
        "APP": {
            "client_id": env.str("GOOGLE_CLIENT_ID"),
            "secret": env.str("GOOGLE_CLIENT_SECRET"),
        },

        "SCOPE": [
            "profile",
            "email",
        ],

        "OAUTH_PKCE_ENABLED": True,
    },
}


# ============================================================
# ALLAUTH - HEADLESS
# ============================================================

# Angular is responsible for authentication interfaces.
HEADLESS_ONLY = True

# Browser-based authentication using Django sessions.
HEADLESS_CLIENTS = ("browser",)

HEADLESS_FRONTEND_URLS = {
    "account_signup": f"{FRONT_END}/dashboard?auth=register",
    "account_login": f"{FRONT_END}/dashboard?auth=login",
    "account_reset_password": f"{FRONT_END}/forgot-password",
    "socialaccount_login_error": f"{FRONT_END}/dashboard?auth=google",
}

# ============================================================
# EMAIL
# ============================================================

MAILER_BACKEND = env.str(
    "EMAIL_BACKEND",
    default="django.core.mail.backends.console.EmailBackend",
)

if MAILER_BACKEND == "django.core.mail.backends.smtp.EmailBackend":
    MAILERS = {
        "default": {
            "BACKEND": MAILER_BACKEND,
            "OPTIONS": {
                "host": env.str("EMAIL_HOST", default="localhost"),
                "port": env.int("EMAIL_PORT", default=587),
                "username": env.str("EMAIL_HOST_USER", default=""),
                "password": env.str("EMAIL_HOST_PASSWORD", default=""),
                "use_tls": env.bool("EMAIL_USE_TLS", default=False),
                "use_ssl": env.bool("EMAIL_USE_SSL", default=False),
                "timeout": env.int("EMAIL_TIMEOUT", default=10),
            },
        },
    }
else:
    MAILERS = {
        "default": {
            "BACKEND": MAILER_BACKEND,
        },
    }

DEFAULT_FROM_EMAIL = env.str(
    "DEFAULT_FROM_EMAIL",
    default="Todo <noreply@notify.el-mehdi.work>",
)


# ============================================================
# CORS
# ============================================================

CORS_ALLOWED_ORIGINS = env.list(
    "CORS_ALLOWED_ORIGINS",
    default=[],
)

CORS_ALLOW_CREDENTIALS = True


# ============================================================
# CSRF
# ============================================================

CSRF_FAILURE_VIEW = "main.views.csrf_failure"

CSRF_TRUSTED_ORIGINS = env.list(
    "CSRF_TRUSTED_ORIGINS",
    default=[],
)

CSRF_COOKIE_SECURE = env.bool(
    "CSRF_COOKIE_SECURE",
    default=True,
)


# ============================================================
# SESSION
# ============================================================

SESSION_COOKIE_HTTPONLY = True

SESSION_COOKIE_SAMESITE = "Lax"

SESSION_COOKIE_SECURE = env.bool(
    "SESSION_COOKIE_SECURE",
    default=True,
)


# ============================================================
# REVERSE PROXY - CADDY
# ============================================================

if env.bool("TRUST_PROXY_HTTPS", default=False):
    SECURE_PROXY_SSL_HEADER = (
        "HTTP_X_FORWARDED_PROTO",
        "https",
    )


# ============================================================
# INTERNATIONALIZATION
# ============================================================

LANGUAGE_CODE = "en-us"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True


# ============================================================
# STATIC FILES
# ============================================================

STATIC_URL = "/static/"

STATIC_ROOT = BASE_DIR / "staticfiles"

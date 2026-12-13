import os

SECRET_KEY = os.environ["SECRET_KEY"]
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "web", "testserver"]
ROOT_URLCONF = "journal.urls"
MIDDLEWARE = ["access.AccessLogMiddleware"]
LANGUAGE_CODE = "ru"
TIME_ZONE = "Asia/Novosibirsk"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {
        "kr.access": {
            "handlers": ["console"],
            "level": "INFO",
            "propagate": False,
        }
    },
}

MIDDLEWARE.append("django.middleware.csrf.CsrfViewMiddleware")
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": ["/app/templates"],
}]
API_URL = os.environ["API_URL"]
SERVICE_TOKEN = os.environ["SERVICE_TOKEN"]
DATA_UPLOAD_MAX_MEMORY_SIZE = 8192

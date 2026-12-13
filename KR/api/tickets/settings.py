import os

SECRET_KEY = os.environ["SECRET_KEY"]
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "api", "testserver"]
ROOT_URLCONF = "tickets.urls"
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

INSTALLED_APPS = ["tickets"]
SERVICE_TOKEN = os.environ["SERVICE_TOKEN"]
DATA_UPLOAD_MAX_MEMORY_SIZE = 8192
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "tickets",
        "HOST": "db",
        "USER": "tickets",
        "PASSWORD": os.environ["DB_PASSWORD"],
        "OPTIONS": {"connect_timeout": 3},
    },
}

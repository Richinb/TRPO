import os
from pathlib import Path
SECRET_KEY = os.environ["SECRET_KEY"]
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]
ROOT_URLCONF = "desk.urls"
INSTALLED_APPS = ["desk"]
MIDDLEWARE = [
    "desk.middleware.AccessLogMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
]
TEMPLATES = [dict(BACKEND="django.template.backends.django.DjangoTemplates",
                  DIRS=[Path(os.environ["TEMPLATE_DIR"])], APP_DIRS=True)]
DATABASES = {"default": dict(ENGINE="django.db.backends.postgresql",
    NAME="tickets", HOST="db", USER="lab2", PASSWORD=os.environ["DB_PASSWORD"])}
LANGUAGE_CODE = "ru"
TIME_ZONE = "Asia/Novosibirsk"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "access_file": {
            "class": "logging.FileHandler",
            "filename": str(Path(os.environ["LOG_DIR"]) / os.environ["LOG_FILE"]),
            "encoding": "utf-8",
        },
    },
    "loggers": {
        "desk.access": {
            "handlers": ["access_file"],
            "level": "INFO",
            "propagate": False,
        },
    },
}

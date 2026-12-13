import os
SECRET_KEY = os.environ["SECRET_KEY"]
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]
ROOT_URLCONF = "desk.urls"
INSTALLED_APPS = ["desk"]
MIDDLEWARE = ["django.middleware.csrf.CsrfViewMiddleware"]
TEMPLATES = [dict(BACKEND="django.template.backends.django.DjangoTemplates",
                  DIRS=["templates"], APP_DIRS=True)]
DATABASES = {"default": dict(ENGINE="django.db.backends.postgresql",
    NAME="tickets", HOST="db", USER="lab2", PASSWORD=os.environ["DB_PASSWORD"])}
LANGUAGE_CODE = "ru"
TIME_ZONE = "Asia/Novosibirsk"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

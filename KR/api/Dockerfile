FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
ARG CA_PATH
RUN --mount=type=bind,source=.,target=/src --mount=type=secret,id=ca PIP_CERT=${CA_PATH:-/etc/ssl/certs/ca-certificates.crt} pip install --no-cache-dir -r /src/requirements.txt && cp -R /src/. /app/
USER 10001
EXPOSE 8000
CMD ["sh", "-c", "python manage.py migrate --noinput && exec gunicorn --bind 0.0.0.0:8000 --workers 2 tickets.wsgi:application"]

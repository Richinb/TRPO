# Лабораторная работа № 2 · вариант 2

«Журнал заявок в техподдержку». Django, PostgreSQL и Docker Compose.

## Запуск

В Debian 12 с установленными Docker Engine и Docker Compose v2 откройте каталог LAB2.

```sh
sh init.sh
docker compose up -d --build
docker compose ps
docker compose exec -T web python manage.py test
```

Откройте http://127.0.0.1:8007. Добавьте заявку, затем закройте её. PostgreSQL хранит записи в томе pgdata. Команда `docker compose down` останавливает сервисы, сохраняя данные. Скрипт init.sh создаёт исключённый из Git файл .env.

## Публикация

Выполните из LAB2 после входа в свою учётную запись Docker Hub. Замените DOCKERHUB_USER на своё имя пользователя.

```sh
export APP_IMAGE=DOCKERHUB_USER/trpo-lab2:1.0
docker tag trpo-lab2:1.0 "$APP_IMAGE"
docker push "$APP_IMAGE"
docker compose pull web
docker compose up -d --no-build
```

Добавьте LAB2 в корень учебного репозитория labs.git. В отчёт вставьте его адрес, снимок клонированной папки на учебной ВМ и снимок опубликованного образа в Docker Hub. В архиве сохранены снимок приложения, вывод команд и тестов из выполненной облачной проверки.

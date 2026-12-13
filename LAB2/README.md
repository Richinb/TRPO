# Лабораторная работа № 2 · вариант 2

«Журнал заявок в техподдержку». Django, PostgreSQL и Docker Compose.

## Запуск опубликованного образа

В Debian 12 с установленными Docker Engine и Docker Compose v2 выполните:

```sh
git clone https://github.com/Richinb/TRPO.git
cd TRPO/LAB2
sh init.sh
docker compose pull
docker compose up -d
docker compose ps
docker compose exec -T web python manage.py test
```

Compose использует образ `richinb/trpo:lab2` из Docker Hub. Откройте http://127.0.0.1:8007. Добавьте заявку, затем закройте её. PostgreSQL хранит записи в томе pgdata. Команда `docker compose down` останавливает сервисы, сохраняя данные. Скрипт init.sh создаёт исключённый из Git файл .env.

## Сборка из исходников

Из каталога LAB2 выполните:

```sh
sh init.sh
docker build -t trpo-lab2:1.0 .
APP_IMAGE=trpo-lab2:1.0 docker compose up -d --pull missing
```

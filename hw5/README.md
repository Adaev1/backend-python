# Сервис комментариев

Django REST API для постов и комментариев.

## Запуск

### Локально

```bash
make setup
make run
```

### Docker

```bash
docker-compose up --build
```

После запуска контейнеров нужно применить миграции:

```bash
docker exec comments-web python manage.py migrate
```

## Миграции

Создание миграций:

```bash
make makemigrations
```

Применение миграций:

```bash
make migrate
```

При первом запуске миграция `0002_mock_data` создаст тестовые данные: 3 пользователя, 3 поста и 4 комментария.

## API

- `GET /api/users/` — список пользователей
- `GET /api/posts/` — список постов
- `POST /api/posts/` — создать пост
- `POST /api/posts/{id}/like/` — лайкнуть пост
- `GET /api/posts/stats/` — статистика постов
- `GET /api/comments/` — список комментариев
- `GET /api/comments/?post_id=1` — комментарии к посту
- `POST /api/comments/` — создать комментарий
- `POST /api/comments/{id}/like/` — лайкнуть комментарий

Swagger: `http://localhost:8000/swagger/`

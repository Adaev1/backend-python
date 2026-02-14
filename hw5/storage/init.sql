-- структура базы данных
-- основные таблицы создаются через Django миграции (manage.py migrate)
-- здесь описана схема для понимания структуры хранилища

-- пользователи: стандартная модель Django auth_user
-- посты: id, author_id (FK -> user), title, text, likes_count, created_at, updated_at
-- комментарии: id, author_id (FK -> user), post_id (FK -> post), text, likes_count, created_at, updated_at


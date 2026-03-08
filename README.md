# ИдёмВКино

Дипломный проект — сайт для бронирования билетов в кинотеатр онлайн.

## Что это такое
Сайт позволяет просматривать расписание сеансов и бронировать билеты. 
Есть админка для управления залами, фильмами и сеансами.

## Стек
- Python 3.14 + Django 6.0
- PostgreSQL
- HTML, CSS, JavaScript

## Структура папок
```
kinosite/
└── backend/
    ├── backend/       - настройки проекта
    ├── cinema/        - основное приложение (модели, views, urls)
    ├── static/        - css, js, картинки
    ├── templates/     - html шаблоны
    │   ├── admin_panel/
    │   └── client/
    ├── media/         - постеры фильмов и qr-коды
    └── manage.py
```

## Как запустить

Сначала нужно установить зависимости:
```
pip install django pillow qrcode psycopg2-binary
```

Создать базу данных в PostgreSQL:
```sql
CREATE DATABASE kinosite;
ALTER USER postgres WITH PASSWORD 'ваш_пароль';
```

В файле backend/settings.py поменять пароль на свой:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'kinosite',
        'USER': 'postgres',
        'PASSWORD': 'ваш_пароль',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}
```

Применить миграции:
```
cd backend
python manage.py migrate
```

Создать админа:
```
python manage.py createsuperuser
```

Запустить:
```
python manage.py runserver
```

## Страницы

- `http://127.0.0.1:8000/` — главная для пользователей
- `http://127.0.0.1:8000/admin-panel/login/` — вход для администратора

## Что умеет администратор
- создавать и редактировать залы
- добавлять фильмы
- создавать расписание сеансов
- настраивать цены на билеты
- смотреть все бронирования

## Что умеет пользователь
- смотреть расписание по датам
- выбирать место в зале
- бронировать билет и получать QR-код
# ИдёмВКино

Дипломный проект — сайт для бронирования билетов в кинотеатр онлайн.

## Что это такое
Сайт позволяет просматривать расписание сеансов и бронировать билеты. 
Есть админка для управления залами, фильмами и сеансами.

## Стек
- Python 3.14 + Django 6.0 + Django REST Framework
- PostgreSQL
- React + React Router + Vite
- HTML, CSS, JavaScript

## Структура папок
```
kinosite/
├── backend/           - Django backend
│   ├── backend/       - настройки проекта
│   ├── cinema/        - основное приложение (модели, views, urls, serializers)
│   ├── static/        - css, js, картинки
│   ├── templates/     - html шаблоны админки
│   │   └── admin_panel/
│   ├── media/         - постеры фильмов и qr-коды
│   └── manage.py
└── frontend/          - React frontend
    ├── src/
    │   ├── pages/     - страницы приложения
    │   │   ├── IndexPage.jsx    - главная с афишей
    │   │   ├── HallPage.jsx     - схема зала
    │   │   ├── PaymentPage.jsx  - оформление брони
    │   │   └── TicketPage.jsx   - билет с QR-кодом
    │   ├── App.jsx    - роутинг
    │   └── main.jsx   - точка входа
    └── index.html
```

## Как запустить

### Backend

Установить зависимости:
```
pip install django djangorestframework django-cors-headers pillow qrcode psycopg2-binary
```

Создать базу данных в PostgreSQL:
```sql
CREATE DATABASE kinosite;
ALTER USER postgres WITH PASSWORD 'ваш_пароль';
```

В файле `backend/settings.py` поменять пароль на свой в блоке DATABASES.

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

### Frontend
```
cd frontend
npm install
npm run dev
```

## Страницы

**Пользователь** (React, http://localhost:5173):
- `/` — главная с афишей и расписанием по датам
- `/session/:id/hall` — схема зала с выбором мест
- `/session/:id/booking` — оформление бронирования
- `/ticket/:id` — билет с QR-кодом

**Администратор** (Django, http://127.0.0.1:8000):
- `http://127.0.0.1:8000/admin-panel/login/` — вход

## Что умеет администратор
- создавать и редактировать залы
- добавлять и удалять фильмы
- создавать и редактировать расписание сеансов
- настраивать цены на билеты
- смотреть все бронирования

## Что умеет пользователь
- смотреть расписание по датам
- выбирать место в зале
- бронировать билет и получать QR-код
# AutoCRM - CRM для авто-инструкторов

Современная CRM система для управления авто-инструкторами и их расписанием. Разработана на Flask с использованием PostgreSQL.

## Особенности

- 🚗 Управление авто-инструкторами
- 📅 Система бронирования временных слотов
- 🔗 Одноразовые ссылки для регистрации
- 👨‍💼 Админ панель для управления
- 📱 Адаптивный дизайн в стиле Apple
- 🔒 Безопасная аутентификация

## Технологии

- **Backend**: Flask, SQLAlchemy, Flask-Login
- **Database**: PostgreSQL
- **Frontend**: HTML, CSS (стиль Apple)
- **Font**: Inter (Netflix Sans)

## Быстрый запуск

### 1. Клонирование репозитория
```bash
git clone <repository-url>
cd crm_for_auto
```

### 2. Запуск проекта
```bash
# Автоматический запуск всего проекта
./start.sh
```

### 3. Остановка проекта
```bash
# Остановка проекта
./stop.sh
```

## Ручная установка и запуск

### 1. Запуск PostgreSQL в Docker
```bash
# Остановить локальный PostgreSQL (если установлен)
sudo systemctl stop postgresql

# Запустить PostgreSQL контейнер
sudo docker-compose up -d postgres
```

### 2. Установка зависимостей Python
```bash
# Создать виртуальное окружение
python3 -m venv venv

# Активировать виртуальное окружение
source venv/bin/activate

# Установить зависимости
pip install -r requirements.txt
```

### 3. Запуск приложения
```bash
# Активировать виртуальное окружение
source venv/bin/activate

# Запустить приложение
python app.py
```

Приложение будет доступно по адресу: http://localhost:5000

## Доступы

- **Главная страница**: http://localhost:5000
- **Страница входа**: http://localhost:5000/login
- **Админ панель**: http://localhost:5000/admin/
  - Email: `admin@example.com`
  - Пароль: `admin123`

## Структура проекта

```
crm_for_auto/
├── app.py                 # Главный файл приложения
├── config.py             # Конфигурация
├── requirements.txt      # Зависимости
├── docker-compose.yml   # Docker конфигурация
├── start.sh             # Скрипт запуска
├── stop.sh              # Скрипт остановки
├── models/              # Модели базы данных
│   ├── __init__.py
│   ├── user.py
│   ├── instructor.py
│   ├── time_slot.py
│   ├── booking.py
│   └── registration_link.py
├── forms/               # Формы
│   ├── __init__.py
│   ├── auth_forms.py
│   ├── instructor_forms.py
│   ├── booking_forms.py
│   └── admin_forms.py
├── routes/              # Роуты
│   ├── __init__.py
│   ├── auth.py
│   ├── instructor.py
│   ├── admin.py
│   └── public.py
└── templates/           # HTML шаблоны
    ├── base.html
    ├── auth/
    ├── public/
    ├── instructor/
    └── admin/
```

## Функциональность

### Публичная часть
- Просмотр списка инструкторов
- Детальная страница инструктора
- Бронирование временных слотов

### Панель инструктора
- Дашборд с сегодняшними занятиями
- Управление профилем
- Добавление/удаление временных слотов
- Просмотр бронирований

### Админ панель
- Статистика системы
- Управление инструкторами
- Просмотр всех бронирований
- Создание ссылок для регистрации

## Администратор по умолчанию

После первого запуска создается администратор:
- **Email**: admin@example.com
- **Пароль**: admin123

## API Endpoints

### Аутентификация
- `GET/POST /login` - Вход в систему
- `GET /logout` - Выход из системы
- `GET/POST /register/<token>` - Регистрация по ссылке

### Публичные
- `GET /` - Главная страница
- `GET /instructor/<id>` - Страница инструктора
- `GET/POST /book/<slot_id>` - Бронирование слота

### Инструктор
- `GET /dashboard` - Дашборд инструктора
- `GET/POST /profile` - Профиль инструктора
- `GET/POST /time-slots` - Управление расписанием
- `POST /time-slot/<id>/delete` - Удаление слота

### Админ
- `GET /admin/` - Админ дашборд
- `GET /admin/instructors` - Список инструкторов
- `GET /admin/instructor/<id>` - Детали инструктора
- `GET /admin/bookings` - Все бронирования
- `GET/POST /admin/registration-links` - Ссылки регистрации
- `GET /admin/booking/<id>` - Детали бронирования
- `POST /admin/booking/<id>/status` - Изменение статуса

## Цветовая схема

- **Основной цвет**: #ff6b35 (оранжевый)
- **Вторичный**: #000000 (черный)
- **Фон**: #ffffff (белый)
- **Успех**: #34c759 (зеленый)
- **Ошибка**: #ff3b30 (красный)
- **Предупреждение**: #ff9500 (оранжевый)

## Устранение неполадок

### Проблемы с Docker
```bash
# Проверить статус Docker
sudo systemctl status docker

# Перезапустить Docker
sudo systemctl restart docker

# Добавить пользователя в группу docker
sudo usermod -aG docker $USER
```

### Проблемы с PostgreSQL
```bash
# Остановить локальный PostgreSQL
sudo systemctl stop postgresql

# Проверить статус контейнера
sudo docker-compose ps

# Посмотреть логи контейнера
sudo docker-compose logs postgres
```

### Проблемы с Python
```bash
# Пересоздать виртуальное окружение
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Лицензия

MIT License 
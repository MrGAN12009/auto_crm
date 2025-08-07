#!/bin/bash

echo "🚀 Запуск AutoCRM..."

# Проверяем, что Docker установлен
if ! command -v docker &> /dev/null; then
    echo "❌ Docker не установлен. Установите Docker и попробуйте снова."
    exit 1
fi

# Проверяем, что Docker Compose установлен
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose не установлен. Установите Docker Compose и попробуйте снова."
    exit 1
fi

# Останавливаем локальный PostgreSQL если он запущен
echo "📦 Останавливаем локальный PostgreSQL..."
sudo systemctl stop postgresql 2>/dev/null || true

# Запускаем PostgreSQL контейнер
echo "🐳 Запускаем PostgreSQL контейнер..."
sudo docker-compose up -d postgres

# Ждем, пока PostgreSQL запустится
echo "⏳ Ждем запуска PostgreSQL..."
sleep 10

# Проверяем статус контейнера
if ! sudo docker-compose ps | grep -q "Up"; then
    echo "❌ Ошибка запуска PostgreSQL контейнера"
    sudo docker-compose logs postgres
    exit 1
fi

echo "✅ PostgreSQL запущен успешно!"

# Активируем виртуальное окружение
echo "🐍 Активируем виртуальное окружение..."
source venv/bin/activate

# Устанавливаем зависимости если нужно
if [ ! -d "venv" ]; then
    echo "📦 Создаем виртуальное окружение..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
fi

# Запускаем Flask приложение
echo "🌐 Запускаем Flask приложение..."
echo "📍 Приложение будет доступно по адресу: http://localhost:5000"
echo "👤 Админ панель: http://localhost:5000/admin/ (admin@example.com / admin123)"
echo "🔐 Страница входа: http://localhost:5000/login"
echo ""
echo "Для остановки нажмите Ctrl+C"

python app.py 
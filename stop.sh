#!/bin/bash

echo "🛑 Остановка AutoCRM..."

# Останавливаем контейнеры
echo "🐳 Останавливаем Docker контейнеры..."
sudo docker-compose down

# Запускаем локальный PostgreSQL обратно
echo "📦 Запускаем локальный PostgreSQL..."
sudo systemctl start postgresql

echo "✅ Проект остановлен!"
echo "📍 Локальный PostgreSQL запущен обратно" 
#!/usr/bin/env python3
"""
Тестовый скрипт для проверки создания инструктора
"""

import requests
from datetime import datetime, timedelta
import secrets

# URL приложения
BASE_URL = "http://localhost:5000"

def test_registration():
    """Тестирует процесс регистрации инструктора"""
    
    print("🧪 Тестирование создания инструктора...")
    
    # 1. Создаем ссылку для регистрации через админ панель
    print("1. Создание ссылки для регистрации...")
    
    # Сначала нужно войти как админ
    session = requests.Session()
    
    # Получаем страницу входа для получения CSRF токена
    login_response = session.get(f"{BASE_URL}/login")
    if login_response.status_code != 200:
        print(f"❌ Ошибка получения страницы входа: {login_response.status_code}")
        return
    
    # Извлекаем CSRF токен из HTML
    import re
    csrf_match = re.search(r'name="csrf_token" value="([^"]+)"', login_response.text, re.DOTALL)
    if not csrf_match:
        print("❌ Не удалось найти CSRF токен")
        print("HTML страницы:")
        print(login_response.text[:500])
        return
    
    csrf_token = csrf_match.group(1)
    print(f"✅ Найден CSRF токен: {csrf_token[:20]}...")
    
    # Входим как админ
    login_data = {
        'csrf_token': csrf_token,
        'email': 'admin@example.com',
        'password': 'admin123',
        'submit': 'Войти'
    }
    
    login_response = session.post(f"{BASE_URL}/login", data=login_data)
    if login_response.status_code != 200:
        print(f"❌ Ошибка входа: {login_response.status_code}")
        return
    
    print("✅ Вход выполнен успешно")
    
    # 2. Создаем ссылку для регистрации
    print("2. Создание ссылки для регистрации...")
    
    # Получаем страницу создания ссылок
    links_response = session.get(f"{BASE_URL}/admin/registration-links")
    if links_response.status_code != 200:
        print(f"❌ Ошибка получения страницы ссылок: {links_response.status_code}")
        return
    
    # Извлекаем CSRF токен для формы создания ссылки
    csrf_match = re.search(r'name="csrf_token" value="([^"]+)"', links_response.text, re.DOTALL)
    if not csrf_match:
        print("❌ Не удалось найти CSRF токен для создания ссылки")
        return
    
    csrf_token = csrf_match.group(1)
    
    # Создаем ссылку
    link_data = {
        'csrf_token': csrf_token,
        'submit': 'Создать ссылку'
    }
    
    create_link_response = session.post(f"{BASE_URL}/admin/registration-links", data=link_data)
    if create_link_response.status_code != 200:
        print(f"❌ Ошибка создания ссылки: {create_link_response.status_code}")
        return
    
    print("✅ Ссылка для регистрации создана")
    
    # 3. Извлекаем токен ссылки из базы данных (через админ панель)
    print("3. Получение токена ссылки...")
    
    # Получаем список ссылок
    links_response = session.get(f"{BASE_URL}/admin/registration-links")
    
    # Ищем активную ссылку
    token_match = re.search(r'<code>([a-zA-Z0-9_-]+)</code>', links_response.text)
    if not token_match:
        print("❌ Не удалось найти токен ссылки")
        print("HTML страницы ссылок:")
        print(links_response.text[:500])
        return
    
    registration_token = token_match.group(1)
    print(f"✅ Найден токен: {registration_token}")
    
    # 4. Тестируем регистрацию инструктора
    print("4. Тестирование регистрации инструктора...")
    
    # Получаем страницу регистрации
    register_response = session.get(f"{BASE_URL}/register/{registration_token}")
    if register_response.status_code != 200:
        print(f"❌ Ошибка получения страницы регистрации: {register_response.status_code}")
        return
    
    # Извлекаем CSRF токен для формы регистрации
    csrf_match = re.search(r'name="csrf_token" value="([^"]+)"', register_response.text, re.DOTALL)
    if not csrf_match:
        print("❌ Не удалось найти CSRF токен для регистрации")
        return
    
    csrf_token = csrf_match.group(1)
    
    # Данные для регистрации
    test_email = f"test_instructor_{secrets.token_hex(4)}@example.com"
    registration_data = {
        'csrf_token': csrf_token,
        'email': test_email,
        'password': 'testpass123',
        'password2': 'testpass123',
        'name': 'Тестовый Инструктор',
        'phone': '+7 999 123-45-67',
        'experience_years': '5',
        'bio': 'Опытный инструктор с 5-летним стажем',
        'hourly_rate': '1500.0',
        'submit': 'Зарегистрироваться'
    }
    
    # Отправляем форму регистрации
    register_response = session.post(f"{BASE_URL}/register/{registration_token}", data=registration_data)
    
    if register_response.status_code == 200:
        # Проверяем, есть ли сообщение об успехе
        if 'Регистрация успешно завершена' in register_response.text:
            print("✅ Регистрация инструктора прошла успешно!")
            print(f"📧 Email: {test_email}")
            print(f"🔑 Пароль: testpass123")
        else:
            print("❌ Регистрация не удалась")
            print("Содержимое ответа:")
            print(register_response.text[:500])
    else:
        print(f"❌ Ошибка регистрации: {register_response.status_code}")
        print("Содержимое ответа:")
        print(register_response.text[:500])

if __name__ == "__main__":
    test_registration() 
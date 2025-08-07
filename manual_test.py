#!/usr/bin/env python3
"""
Ручной тест для проверки создания инструктора
"""

import requests
from bs4 import BeautifulSoup

def manual_test():
    """Ручной тест регистрации"""
    
    print("🧪 Ручной тест создания инструктора...")
    print("📝 Инструкции:")
    print("1. Откройте http://localhost:5000/admin/ в браузере")
    print("2. Войдите как admin@example.com / admin123")
    print("3. Перейдите в раздел 'Ссылки для регистрации'")
    print("4. Создайте новую ссылку")
    print("5. Скопируйте токен ссылки и введите его ниже")
    
    # Получаем токен от пользователя
    token = input("\nВведите токен ссылки: ").strip()
    
    if not token:
        print("❌ Токен не введен")
        return
    
    print(f"✅ Используем токен: {token}")
    
    # Тестируем регистрацию с этим токеном
    session = requests.Session()
    
    # Получаем страницу регистрации
    print("1. Получение страницы регистрации...")
    register_response = session.get(f"http://localhost:5000/register/{token}")
    
    if register_response.status_code != 200:
        print(f"❌ Ошибка получения страницы регистрации: {register_response.status_code}")
        return
    
    # Находим CSRF токен для регистрации
    soup = BeautifulSoup(register_response.text, 'html.parser')
    csrf_input = soup.find('input', {'name': 'csrf_token'})
    
    if not csrf_input:
        print("❌ CSRF токен для регистрации не найден")
        return
    
    csrf_token = csrf_input.get('value')
    print(f"✅ CSRF токен найден: {csrf_token[:20]}...")
    
    # Отправляем форму регистрации
    import secrets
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
    
    print("2. Отправка формы регистрации...")
    final_response = session.post(f"http://localhost:5000/register/{token}", data=registration_data)
    
    if final_response.status_code == 200:
        if 'Регистрация успешно завершена' in final_response.text:
            print("✅ Регистрация инструктора прошла успешно!")
            print(f"📧 Email: {test_email}")
            print(f"🔑 Пароль: testpass123")
            print("🎉 Теперь вы можете войти как инструктор!")
        else:
            print("❌ Регистрация не удалась")
            print("Содержимое ответа:")
            print(final_response.text[:500])
    else:
        print(f"❌ Ошибка регистрации: {final_response.status_code}")

if __name__ == "__main__":
    manual_test() 
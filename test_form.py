#!/usr/bin/env python3
"""
Простой тест для проверки работы форм
"""

import requests
import re

def test_form():
    """Тестирует работу форм"""
    
    print("🧪 Тестирование форм...")
    
    # Получаем страницу входа
    response = requests.get("http://localhost:5000/login")
    
    if response.status_code != 200:
        print(f"❌ Ошибка получения страницы: {response.status_code}")
        return
    
    print("✅ Страница получена успешно")
    
    # Ищем CSRF токен
    csrf_match = re.search(r'name="csrf_token" value="([^"]+)"', response.text)
    if csrf_match:
        csrf_token = csrf_match.group(1)
        print(f"✅ CSRF токен найден: {csrf_token[:20]}...")
    else:
        print("❌ CSRF токен не найден")
        print("Ищем hidden_tag...")
        if 'hidden_tag' in response.text:
            print("✅ hidden_tag найден в HTML")
        else:
            print("❌ hidden_tag не найден в HTML")
        
        print("Ищем csrf_token...")
        if 'csrf_token' in response.text:
            print("✅ csrf_token найден в HTML")
        else:
            print("❌ csrf_token не найден в HTML")
        
        print("\nПервые 1000 символов HTML:")
        print(response.text[:1000])
        return
    
    # Тестируем вход
    login_data = {
        'csrf_token': csrf_token,
        'email': 'admin@example.com',
        'password': 'admin123',
        'submit': 'Войти'
    }
    
    login_response = requests.post("http://localhost:5000/login", data=login_data)
    
    if login_response.status_code == 200:
        if 'dashboard' in login_response.url or 'admin' in login_response.url:
            print("✅ Вход выполнен успешно")
        else:
            print("❌ Вход не удался")
            print("URL после входа:", login_response.url)
    else:
        print(f"❌ Ошибка входа: {login_response.status_code}")

if __name__ == "__main__":
    test_form() 
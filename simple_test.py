#!/usr/bin/env python3
"""
Простой тест для проверки создания инструктора
"""

import requests
from bs4 import BeautifulSoup

def test_simple_registration():
    """Простой тест регистрации"""
    
    print("🧪 Простой тест создания инструктора...")
    
    session = requests.Session()
    
    # 1. Получаем страницу входа
    print("1. Получение страницы входа...")
    login_response = session.get("http://localhost:5000/login")
    
    if login_response.status_code != 200:
        print(f"❌ Ошибка: {login_response.status_code}")
        return
    
    # 2. Парсим HTML и находим CSRF токен
    print("2. Поиск CSRF токена...")
    soup = BeautifulSoup(login_response.text, 'html.parser')
    csrf_input = soup.find('input', {'name': 'csrf_token'})
    
    if not csrf_input:
        print("❌ CSRF токен не найден")
        return
    
    csrf_token = csrf_input.get('value')
    print(f"✅ CSRF токен найден: {csrf_token[:20]}...")
    
    # 3. Входим как админ
    print("3. Вход как админ...")
    login_data = {
        'csrf_token': csrf_token,
        'email': 'admin@example.com',
        'password': 'admin123',
        'submit': 'Войти'
    }
    
    login_response = session.post("http://localhost:5000/login", data=login_data, allow_redirects=True)
    
    if login_response.status_code != 200:
        print(f"❌ Ошибка входа: {login_response.status_code}")
        return
    
    print("✅ Вход выполнен успешно")
    
    # 4. Получаем страницу создания ссылок
    print("4. Получение страницы создания ссылок...")
    links_response = session.get("http://localhost:5000/admin/registration-links")
    
    if links_response.status_code != 200:
        print(f"❌ Ошибка получения страницы ссылок: {links_response.status_code}")
        return
    
    # 5. Находим CSRF токен для создания ссылки
    soup = BeautifulSoup(links_response.text, 'html.parser')
    csrf_input = soup.find('input', {'name': 'csrf_token'})
    
    if not csrf_input:
        print("❌ CSRF токен для создания ссылки не найден")
        return
    
    csrf_token = csrf_input.get('value')
    print(f"✅ CSRF токен для ссылки найден: {csrf_token[:20]}...")
    
    # 6. Создаем ссылку
    print("5. Создание ссылки для регистрации...")
    link_data = {
        'csrf_token': csrf_token,
        'submit': 'Создать ссылку'
    }
    
    create_response = session.post("http://localhost:5000/admin/registration-links", data=link_data, allow_redirects=True)
    
    if create_response.status_code != 200:
        print(f"❌ Ошибка создания ссылки: {create_response.status_code}")
        return
    
    print("✅ Ссылка создана")
    
    # 7. Получаем токен ссылки
    print("6. Получение токена ссылки...")
    links_response = session.get("http://localhost:5000/admin/registration-links")
    soup = BeautifulSoup(links_response.text, 'html.parser')
    
    # Ищем input с readonly атрибутом (это поле с полной ссылкой)
    readonly_inputs = soup.find_all('input', {'readonly': True})
    if not readonly_inputs:
        print("❌ Ссылки не найдены")
        print("🔍 Проверяем содержимое страницы...")
        if "Нет созданных ссылок" in links_response.text:
            print("❌ Найдена надпись 'Нет созданных ссылок'")
        else:
            print("✅ Надпись 'Нет созданных ссылок' не найдена")
        
        # Сохраняем HTML для анализа
        with open('debug_page.html', 'w', encoding='utf-8') as f:
            f.write(links_response.text)
        print("💾 HTML сохранен в debug_page.html")
        return
    
    # Берем первую ссылку и извлекаем токен
    full_url = readonly_inputs[0].get('value')
    if not full_url:
        print("❌ URL ссылки не найден")
        return
    
    # Извлекаем токен из URL
    registration_token = full_url.split('/')[-1]
    print(f"✅ Найден токен: {registration_token}")
    
    # 8. Тестируем регистрацию
    print("7. Тестирование регистрации...")
    register_response = session.get(f"http://localhost:5000/register/{registration_token}")
    
    if register_response.status_code != 200:
        print(f"❌ Ошибка получения страницы регистрации: {register_response.status_code}")
        return
    
    # 9. Находим CSRF токен для регистрации
    soup = BeautifulSoup(register_response.text, 'html.parser')
    csrf_input = soup.find('input', {'name': 'csrf_token'})
    
    if not csrf_input:
        print("❌ CSRF токен для регистрации не найден")
        return
    
    csrf_token = csrf_input.get('value')
    
    # 10. Отправляем форму регистрации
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
    
    final_response = session.post(f"http://localhost:5000/register/{registration_token}", data=registration_data)
    
    if final_response.status_code == 200:
        if 'Регистрация успешно завершена' in final_response.text:
            print("✅ Регистрация инструктора прошла успешно!")
            print(f"📧 Email: {test_email}")
            print(f"🔑 Пароль: testpass123")
        else:
            print("❌ Регистрация не удалась")
            print("Содержимое ответа:")
            print(final_response.text[:500])
    else:
        print(f"❌ Ошибка регистрации: {final_response.status_code}")

if __name__ == "__main__":
    test_simple_registration() 
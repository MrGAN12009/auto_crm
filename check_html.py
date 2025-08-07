#!/usr/bin/env python3
"""
Проверка HTML страницы с ссылками
"""

import requests
from bs4 import BeautifulSoup

def check_html():
    """Проверяет HTML страницы с ссылками"""
    
    session = requests.Session()
    
    # Входим как админ
    login_response = session.get("http://localhost:5000/login")
    soup = BeautifulSoup(login_response.text, 'html.parser')
    csrf_input = soup.find('input', {'name': 'csrf_token'})
    csrf_token = csrf_input.get('value')
    
    login_data = {
        'csrf_token': csrf_token,
        'email': 'admin@example.com',
        'password': 'admin123',
        'submit': 'Войти'
    }
    
    session.post("http://localhost:5000/login", data=login_data)
    
    # Создаем ссылку
    links_response = session.get("http://localhost:5000/admin/registration-links")
    soup = BeautifulSoup(links_response.text, 'html.parser')
    csrf_input = soup.find('input', {'name': 'csrf_token'})
    csrf_token = csrf_input.get('value')
    
    link_data = {
        'csrf_token': csrf_token,
        'submit': 'Создать ссылку'
    }
    
    session.post("http://localhost:5000/admin/registration-links", data=link_data)
    
    # Получаем страницу снова
    links_response = session.get("http://localhost:5000/admin/registration-links")
    soup = BeautifulSoup(links_response.text, 'html.parser')
    
    print("🔍 Анализ HTML страницы с ссылками:")
    print(f"📄 Размер HTML: {len(links_response.text)} символов")
    
    # Ищем все input элементы
    inputs = soup.find_all('input')
    print(f"📝 Найдено input элементов: {len(inputs)}")
    
    for i, inp in enumerate(inputs):
        print(f"  {i+1}. name='{inp.get('name', 'N/A')}', type='{inp.get('type', 'N/A')}', readonly='{inp.get('readonly', 'N/A')}'")
    
    # Ищем все div элементы
    divs = soup.find_all('div')
    print(f"📦 Найдено div элементов: {len(divs)}")
    
    # Ищем текст "Нет созданных ссылок"
    if "Нет созданных ссылок" in links_response.text:
        print("❌ Найдена надпись 'Нет созданных ссылок'")
    else:
        print("✅ Надпись 'Нет созданных ссылок' не найдена")
    
    # Ищем текст "Ссылка для регистрации"
    if "Ссылка для регистрации" in links_response.text:
        print("✅ Найдена надпись 'Ссылка для регистрации'")
    else:
        print("❌ Надпись 'Ссылка для регистрации' не найдена")
    
    # Сохраняем HTML в файл для анализа
    with open('debug_links.html', 'w', encoding='utf-8') as f:
        f.write(links_response.text)
    print("💾 HTML сохранен в файл debug_links.html")

if __name__ == "__main__":
    check_html() 
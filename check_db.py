#!/usr/bin/env python3
"""
Проверка базы данных
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from models.user import db, User
from models.instructor import Instructor
from models.registration_link import RegistrationLink

def check_database():
    """Проверяет содержимое базы данных"""
    
    app = create_app()
    
    with app.app_context():
        print("🔍 Проверка базы данных...")
        
        # Проверяем пользователей
        users = User.query.all()
        print(f"👥 Пользователей: {len(users)}")
        for user in users:
            print(f"  - {user.email} (админ: {user.is_admin})")
        
        # Проверяем инструкторов
        instructors = Instructor.query.all()
        print(f"🚗 Инструкторов: {len(instructors)}")
        for instructor in instructors:
            print(f"  - {instructor.name} ({instructor.user.email})")
        
        # Проверяем ссылки для регистрации
        links = RegistrationLink.query.all()
        print(f"🔗 Ссылок для регистрации: {len(links)}")
        for link in links:
            print(f"  - {link.token} (использована: {link.is_used}, истекла: {link.is_expired()})")
        
        print("\n✅ Проверка завершена")

if __name__ == "__main__":
    check_database() 
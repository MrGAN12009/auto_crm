from .auth import auth_bp
from .instructor import instructor_bp
from .admin import admin_bp
from .public import public_bp

__all__ = ['auth_bp', 'instructor_bp', 'admin_bp', 'public_bp'] 
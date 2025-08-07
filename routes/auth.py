from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from models.user import User, db
from models.instructor import Instructor
from models.registration_link import RegistrationLink
from forms.auth_forms import LoginForm, RegistrationForm
from datetime import datetime

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('instructor.dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            next_page = request.args.get('next')
            if not next_page or not next_page.startswith('/'):
                next_page = url_for('instructor.dashboard')
            return redirect(next_page)
        flash('Неверный email или пароль', 'error')
    return render_template('auth/login.html', form=form)

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

@auth_bp.route('/register/<token>', methods=['GET', 'POST'])
def register(token):
    if current_user.is_authenticated:
        return redirect(url_for('instructor.dashboard'))
    
    registration_link = RegistrationLink.query.filter_by(token=token).first()
    if not registration_link or not registration_link.is_valid():
        flash('Недействительная ссылка для регистрации', 'error')
        return redirect(url_for('auth.login'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        # Check if user already exists
        if User.query.filter_by(email=form.email.data).first():
            flash('Пользователь с таким email уже существует', 'error')
            return render_template('auth/register.html', form=form)
        
        # Create user
        user = User(email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.flush()  # Get user ID
        
        # Create instructor profile
        instructor = Instructor(
            user_id=user.id,
            name=form.name.data,
            phone=form.phone.data,
            experience_years=form.experience_years.data,
            bio=form.bio.data or '',
            hourly_rate=form.hourly_rate.data or 0
        )
        db.session.add(instructor)
        
        # Mark registration link as used
        registration_link.is_used = True
        
        db.session.commit()
        
        flash('Регистрация успешно завершена! Теперь вы можете войти.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/register.html', form=form) 
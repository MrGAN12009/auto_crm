from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models.user import User, db
from models.instructor import Instructor
from models.time_slot import TimeSlot
from models.booking import Booking
from models.registration_link import RegistrationLink
from forms.admin_forms import RegistrationLinkForm
from datetime import datetime, date

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    """Decorator to check if user is admin"""
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('Доступ запрещен', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    # Get statistics
    total_instructors = Instructor.query.count()
    total_bookings = Booking.query.count()
    today_bookings = Booking.query.join(TimeSlot).filter(
        TimeSlot.date == date.today()
    ).count()
    
    # Get recent bookings
    recent_bookings = Booking.query.join(TimeSlot).join(Instructor)\
        .order_by(Booking.created_at.desc()).limit(10).all()
    
    return render_template('admin/dashboard.html',
                         total_instructors=total_instructors,
                         total_bookings=total_bookings,
                         today_bookings=today_bookings,
                         recent_bookings=recent_bookings)

@admin_bp.route('/instructors')
@login_required
@admin_required
def instructors():
    instructors = Instructor.query.join(User).order_by(Instructor.created_at.desc()).all()
    return render_template('admin/instructors.html', instructors=instructors)

@admin_bp.route('/instructor/<int:instructor_id>')
@login_required
@admin_required
def instructor_detail(instructor_id):
    instructor = Instructor.query.get_or_404(instructor_id)
    
    # Get instructor's bookings
    bookings = Booking.query.join(TimeSlot).filter(
        TimeSlot.instructor_id == instructor_id
    ).order_by(TimeSlot.date.desc(), TimeSlot.start_time).all()
    
    return render_template('admin/instructor_detail.html', 
                         instructor=instructor, 
                         bookings=bookings)

@admin_bp.route('/bookings')
@login_required
@admin_required
def bookings():
    bookings = Booking.query.join(TimeSlot).join(Instructor)\
        .order_by(Booking.created_at.desc()).all()
    return render_template('admin/bookings.html', bookings=bookings)

@admin_bp.route('/registration-links', methods=['GET', 'POST'])
@login_required
@admin_required
def registration_links():
    form = RegistrationLinkForm()
    if form.validate_on_submit():
        registration_link = RegistrationLink()
        db.session.add(registration_link)
        db.session.commit()
        print(f"✅ Создана ссылка: {registration_link.token}")
        flash('Ссылка для регистрации создана', 'success')
        return redirect(url_for('admin.registration_links'))
    
    # Get all registration links
    links = RegistrationLink.query.order_by(RegistrationLink.created_at.desc()).all()
    print(f"📋 Найдено ссылок: {len(links)}")
    for link in links:
        print(f"  - {link.token} (использована: {link.is_used}, истекла: {link.is_expired()})")
    
    return render_template('admin/registration_links.html', form=form, links=links)

@admin_bp.route('/booking/<int:booking_id>/status', methods=['POST'])
@login_required
@admin_required
def update_booking_status(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    status = request.form.get('status')
    
    if status in ['pending', 'confirmed', 'cancelled']:
        booking.status = status
        db.session.commit()
        flash(f'Статус бронирования обновлен на "{status}"', 'success')
    else:
        flash('Неверный статус', 'error')
    
    return redirect(url_for('admin.booking_detail', booking_id=booking_id))

@admin_bp.route('/booking/<int:booking_id>')
@login_required
@admin_required
def booking_detail(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    return render_template('admin/booking_detail.html', booking=booking) 
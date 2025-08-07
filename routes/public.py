from flask import Blueprint, render_template, redirect, url_for, flash, request
from models.instructor import Instructor
from models.time_slot import TimeSlot
from models.booking import Booking
from models.user import db
from forms.booking_forms import BookingForm
from datetime import date, datetime

public_bp = Blueprint('public', __name__)

@public_bp.route('/')
def index():
    instructors = Instructor.query.filter_by(is_active=True).all()
    return render_template('public/index.html', instructors=instructors)

@public_bp.route('/instructor/<int:instructor_id>')
def instructor_page(instructor_id):
    instructor = Instructor.query.get_or_404(instructor_id)
    
    # Get available time slots for the next 7 days
    today = date.today()
    available_slots = TimeSlot.query.filter_by(
        instructor_id=instructor_id,
        is_available=True
    ).filter(
        TimeSlot.date >= today
    ).order_by(TimeSlot.date, TimeSlot.start_time).all()
    
    return render_template('public/instructor_page.html', 
                         instructor=instructor, 
                         available_slots=available_slots)

@public_bp.route('/book/<int:slot_id>', methods=['GET', 'POST'])
def book_slot(slot_id):
    time_slot = TimeSlot.query.get_or_404(slot_id)
    
    # Check if slot is still available
    if not time_slot.is_available:
        flash('Этот временной слот уже забронирован', 'error')
        return redirect(url_for('public.instructor_page', instructor_id=time_slot.instructor_id))
    
    form = BookingForm()
    if form.validate_on_submit():
        # Double-check availability
        time_slot = TimeSlot.query.get(slot_id)
        if not time_slot or not time_slot.is_available:
            flash('Этот временной слот уже забронирован', 'error')
            return redirect(url_for('public.instructor_page', instructor_id=time_slot.instructor_id))
        
        # Create booking
        booking = Booking(
            time_slot_id=slot_id,
            client_name=form.client_name.data,
            client_phone=form.client_phone.data,
            client_email=form.client_email.data,
            notes=form.notes.data
        )
        
        # Mark slot as unavailable
        time_slot.is_available = False
        
        db.session.add(booking)
        db.session.commit()
        
        flash('Бронирование успешно создано!', 'success')
        return redirect(url_for('public.instructor_page', instructor_id=time_slot.instructor_id))
    
    return render_template('public/book_slot.html', form=form, time_slot=time_slot) 
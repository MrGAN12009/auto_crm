from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models.user import db
from models.instructor import Instructor
from models.time_slot import TimeSlot
from models.booking import Booking
from forms.instructor_forms import InstructorProfileForm, TimeSlotForm
from datetime import datetime, date
import os

instructor_bp = Blueprint('instructor', __name__)

@instructor_bp.route('/dashboard')
@login_required
def dashboard():
    instructor = Instructor.query.filter_by(user_id=current_user.id).first()
    if not instructor:
        flash('Профиль инструктора не найден', 'error')
        return redirect(url_for('auth.logout'))
    
    # Get today's time slots
    today = date.today()
    today_slots = TimeSlot.query.filter_by(
        instructor_id=instructor.id,
        date=today
    ).order_by(TimeSlot.start_time).all()
    
    # Get upcoming bookings
    upcoming_bookings = Booking.query.join(TimeSlot).filter(
        TimeSlot.instructor_id == instructor.id,
        TimeSlot.date >= today
    ).order_by(TimeSlot.date, TimeSlot.start_time).limit(10).all()
    
    return render_template('instructor/dashboard.html', 
                         instructor=instructor, 
                         today_slots=today_slots,
                         upcoming_bookings=upcoming_bookings)

@instructor_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    instructor = Instructor.query.filter_by(user_id=current_user.id).first()
    if not instructor:
        flash('Профиль инструктора не найден', 'error')
        return redirect(url_for('auth.logout'))
    
    form = InstructorProfileForm(obj=instructor)
    if form.validate_on_submit():
        instructor.name = form.name.data
        instructor.phone = form.phone.data
        instructor.experience_years = form.experience_years.data
        instructor.bio = form.bio.data
        instructor.hourly_rate = form.hourly_rate.data
        
        db.session.commit()
        flash('Профиль успешно обновлен', 'success')
        return redirect(url_for('instructor.profile'))
    
    return render_template('instructor/profile.html', form=form, instructor=instructor)

@instructor_bp.route('/time-slots', methods=['GET', 'POST'])
@login_required
def time_slots():
    instructor = Instructor.query.filter_by(user_id=current_user.id).first()
    if not instructor:
        flash('Профиль инструктора не найден', 'error')
        return redirect(url_for('auth.logout'))
    
    form = TimeSlotForm()
    if form.validate_on_submit():
        # Check if time slot already exists
        existing_slot = TimeSlot.query.filter_by(
            instructor_id=instructor.id,
            date=form.date.data,
            start_time=form.start_time.data
        ).first()
        
        if existing_slot:
            flash('Временной слот уже существует', 'error')
        else:
            time_slot = TimeSlot(
                instructor_id=instructor.id,
                date=form.date.data,
                start_time=form.start_time.data,
                end_time=form.end_time.data
            )
            db.session.add(time_slot)
            db.session.commit()
            flash('Временной слот добавлен', 'success')
            return redirect(url_for('instructor.time_slots'))
    
    # Get all time slots for this instructor
    time_slots = TimeSlot.query.filter_by(instructor_id=instructor.id)\
        .order_by(TimeSlot.date.desc(), TimeSlot.start_time).all()
    
    return render_template('instructor/time_slots.html', form=form, time_slots=time_slots)

@instructor_bp.route('/time-slot/<int:slot_id>/delete', methods=['POST'])
@login_required
def delete_time_slot(slot_id):
    instructor = Instructor.query.filter_by(user_id=current_user.id).first()
    if not instructor:
        flash('Профиль инструктора не найден', 'error')
        return redirect(url_for('auth.logout'))
    
    time_slot = TimeSlot.query.filter_by(id=slot_id, instructor_id=instructor.id).first()
    if not time_slot:
        flash('Временной слот не найден', 'error')
        return redirect(url_for('instructor.time_slots'))
    
    # Check if slot is booked
    if time_slot.booking:
        flash('Нельзя удалить забронированный слот', 'error')
    else:
        db.session.delete(time_slot)
        db.session.commit()
        flash('Временной слот удален', 'success')
    
    return redirect(url_for('instructor.time_slots')) 
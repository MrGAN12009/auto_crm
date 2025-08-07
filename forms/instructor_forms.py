from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, IntegerField, DecimalField, DateField, TimeField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange
from wtforms.widgets import TimeInput

class InstructorProfileForm(FlaskForm):
    name = StringField('Имя', validators=[DataRequired(), Length(min=2, max=100)])
    phone = StringField('Телефон', validators=[DataRequired(), Length(min=10, max=20)])
    experience_years = IntegerField('Опыт работы (лет)', validators=[DataRequired(), NumberRange(min=0)])
    bio = TextAreaField('О себе', validators=[Length(max=500)])
    hourly_rate = DecimalField('Стоимость за час', validators=[DataRequired(), NumberRange(min=0)])
    submit = SubmitField('Сохранить')

class TimeSlotForm(FlaskForm):
    date = DateField('Дата', validators=[DataRequired()])
    start_time = TimeField('Время начала', validators=[DataRequired()], widget=TimeInput())
    end_time = TimeField('Время окончания', validators=[DataRequired()], widget=TimeInput())
    submit = SubmitField('Добавить время') 
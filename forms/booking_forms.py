from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class BookingForm(FlaskForm):
    client_name = StringField('Ваше имя', validators=[DataRequired(), Length(min=2, max=100)])
    client_phone = StringField('Ваш телефон', validators=[DataRequired(), Length(min=10, max=20)])
    client_email = StringField('Ваш email', validators=[Email()])
    notes = TextAreaField('Дополнительная информация')
    submit = SubmitField('Забронировать') 
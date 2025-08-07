from flask_wtf import FlaskForm
from wtforms import SubmitField

class RegistrationLinkForm(FlaskForm):
    submit = SubmitField('Создать ссылку для регистрации') 
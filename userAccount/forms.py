import re

from flask_wtf import FlaskForm, RecaptchaField
from wtforms import StringField, SubmitField, PasswordField, SelectField
from wtforms.validators import DataRequired, Email, ValidationError, Length, EqualTo


# Custom validator function to check password requirements
def validate_data(self, data_field):
    p = re.compile(r'(?=.*\d)(?=.*[A-Z])')  # Regular expression to match at least 1 digit and 1 uppercase letter
    if not p.match(data_field.data):
        raise ValidationError("Must contain at least 1 digit and 1 uppercase letter")


# Form for user registration
class RegisterForm(FlaskForm):

    email = StringField(validators=[DataRequired(), Email()])
    first_name = StringField(validators=[DataRequired()])
    last_name = StringField(validators=[DataRequired()])
    role = SelectField('Dropdown', choices=[(0, 'Student'), (1, 'Mentor')])
    password = PasswordField(validators=[DataRequired(), Length(min=8, max=15), validate_data])
    confirm_password = PasswordField(validators=[EqualTo('password', message='Both password fields must be equal')])
    submit = SubmitField()


# For for user login
class LoginForm(FlaskForm):
    email = StringField(validators=[DataRequired(), Email()])
    password = PasswordField(validators=[DataRequired()])
    submit = SubmitField()
    recaptcha = RecaptchaField()

from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField, SelectField
from wtforms.validators import DataRequired


class PreviewForm(FlaskForm):
    submit = SubmitField()


class PostForm(FlaskForm):
    title = StringField(validators=[DataRequired()])
    topic = SelectField('Dropdown', choices=[("Math", 'MATH'), ("Pointless", 'Literally Pointless')])
    body = TextAreaField(validators=[DataRequired()])
    submit = SubmitField()

class PostFormRedirect(FlaskForm):
    title = StringField(validators=[DataRequired()])
    topic = SelectField('Dropdown', choices=[("Math", 'MATH'), ("Pointless", 'Literally Pointless')])
    body = TextAreaField(validators=[DataRequired()])
    submit = SubmitField()
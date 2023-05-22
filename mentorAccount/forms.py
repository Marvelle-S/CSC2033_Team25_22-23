from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField, SelectField
from wtforms.validators import DataRequired


class PreviewForm(FlaskForm):
    edit = SubmitField()
    submit = SubmitField()


class PostForm(FlaskForm):
    title = StringField(validators=[DataRequired()])
    topic = SelectField('Dropdown', choices=[(0, 'MATH'), (1, 'Literally Pointless')])
    body = TextAreaField(validators=[DataRequired()])
    submit = SubmitField()
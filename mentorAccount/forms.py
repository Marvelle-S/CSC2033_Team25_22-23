from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField, SelectField
from wtforms.validators import DataRequired


class PreviewForm(FlaskForm):
    submit = SubmitField()

class EditPreview(FlaskForm):
    submit = SubmitField()


class EditForm(FlaskForm):
    title = StringField(validators=[DataRequired()])
    topic = SelectField('Dropdown', choices=[("Cooking", 'Cooking'), ("Basic first aid", 'Basic first aid'), ("How to do taxes", 'How to do taxes'), ("Home repair and maintenance", 'Home repair and maintenance'), ("Communication", 'Communication'), ("New language", 'New language'), ("Music", 'Music'), ("Digital Skills", 'Digital Skills'), ("Math", 'Math')])
    body = TextAreaField(validators=[DataRequired()])
    submit = SubmitField()


class PostForm(FlaskForm):
    title = StringField(validators=[DataRequired()])
    topic = SelectField('Dropdown', choices=[("Cooking", 'Cooking'), ("Basic first aid", 'Basic first aid'), ("How to do taxes", 'How to do taxes'), ("Home repair and maintenance", 'Home repair and maintenance'), ("Communication", 'Communication'), ("New language", 'New language'), ("Music", 'Music'), ("Digital Skills", 'Digital Skills'), ("Math", 'Math')])
    body = TextAreaField(validators=[DataRequired()])
    submit = SubmitField()


class PostFormRedirect(FlaskForm):
    title = StringField(validators=[DataRequired()])
    topic = SelectField('Dropdown', choices=[("Cooking", 'Cooking'), ("Basic first aid", 'Basic first aid'), ("How to do taxes", 'How to do taxes'), ("Home repair and maintenance", 'Home repair and maintenance'), ("Communication", 'Communication'), ("New language", 'New language'), ("Music", 'Music'), ("Digital Skills", 'Digital Skills'), ("Math", 'Math')])
    body = TextAreaField(validators=[DataRequired()])
    submit = SubmitField()
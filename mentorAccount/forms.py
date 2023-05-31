from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField, SelectField
from wtforms.validators import DataRequired


# Form to preview a post
class PreviewForm(FlaskForm):
    submit = SubmitField()


# Form to edit a previewed post
class EditPreview(FlaskForm):
    submit = SubmitField()


# Form to edit a post
class EditForm(FlaskForm):
    title = StringField(validators=[DataRequired()])
    topic = SelectField('Dropdown', choices=[("Cooking", 'Cooking'), ("Basic first aid", 'Basic first aid'), ("How to do taxes", 'How to do taxes'), ("Home repair and maintenance", 'Home repair and maintenance'), ("Communication", 'Communication'), ("New language", 'New language'), ("Music", 'Music'), ("Digital Skills", 'Digital Skills'), ("Math", 'Math')])
    body = TextAreaField(validators=[DataRequired()])
    submit = SubmitField()


# Form to submit a post
class PostForm(FlaskForm):
    title = StringField(validators=[DataRequired()])
    topic = SelectField('Dropdown', choices=[("Cooking", 'Cooking'), ("Basic first aid", 'Basic first aid'), ("How to do taxes", 'How to do taxes'), ("Home repair and maintenance", 'Home repair and maintenance'), ("Communication", 'Communication'), ("New language", 'New language'), ("Music", 'Music'), ("Digital Skills", 'Digital Skills'), ("Math", 'Math')])
    body = TextAreaField(validators=[DataRequired()])
    submit = SubmitField()


# Form to redirect a post
class PostFormRedirect(FlaskForm):
    title = StringField(validators=[DataRequired()])
    topic = SelectField('Dropdown', choices=[("Cooking", 'Cooking'), ("Basic first aid", 'Basic first aid'), ("How to do taxes", 'How to do taxes'), ("Home repair and maintenance", 'Home repair and maintenance'), ("Communication", 'Communication'), ("New language", 'New language'), ("Music", 'Music'), ("Digital Skills", 'Digital Skills'), ("Math", 'Math')])
    body = TextAreaField(validators=[DataRequired()])
    submit = SubmitField()
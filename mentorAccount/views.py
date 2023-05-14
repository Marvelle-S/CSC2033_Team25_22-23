from flask import render_template, Blueprint
from mentorAccount.forms import PostForm

mentor_blueprint = Blueprint('mentor', __name__, template_folder='templates')


@mentor_blueprint.route('/create')
def create():
    form = PostForm()

    return render_template('mentor/create.html', form=form)


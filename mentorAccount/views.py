from flask import render_template, Blueprint
from mentorAccount.forms import PostForm
from flask_login import login_user, logout_user, login_required, current_user
from app import requires_roles

mentor_blueprint = Blueprint('mentor', __name__, template_folder='templates')


@mentor_blueprint.route('/create')
@login_required
@requires_roles(1)
def create():
    form = PostForm()

    return render_template('mentor/create.html', form=form)


@mentor_blueprint.route('/mentor_homepage')
@login_required
@requires_roles(1)
def mentor_homepage():
    return render_template('mentor/mentor_homepage.html')


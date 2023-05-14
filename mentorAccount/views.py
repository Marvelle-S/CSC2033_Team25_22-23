from flask import render_template, Blueprint

mentor_blueprint = Blueprint('mentor', __name__, template_folder='templates')


@mentor_blueprint.route('/create')
def create():
    return render_template('mentor/create.html', name="PLACEHOLDER")
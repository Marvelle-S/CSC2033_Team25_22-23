from flask import render_template, Blueprint
from flask_login import login_required
from app import requires_roles

admin_blueprint = Blueprint('admin', __name__, template_folder='templates')


@admin_blueprint.route('/admin')
@login_required
@requires_roles(3)
def admin():
    return render_template('admin/admin.html', name="PLACEHOLDER")

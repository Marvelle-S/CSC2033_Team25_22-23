from flask import render_template, Blueprint
from flask_login import login_required
from app import requires_roles
from models import User

admin_blueprint = Blueprint('admin', __name__, template_folder='templates')


@admin_blueprint.route('/admin')
def admin():
    return render_template('admin/admin.html')


@admin_blueprint.route('/view_all_users', methods=['POST'])
def view_all_users():
    return render_template('admin/admin.html', current_users=User.query.all())


@admin_blueprint.route('/logs', methods=['POST'])
def logs():
    return render_template('admin/admin.html')

from flask import render_template, Blueprint, flash, request, redirect, url_for
from flask_login import login_required
from app import requires_roles
from models import User
from database import db

admin_blueprint = Blueprint('admin', __name__, template_folder='templates')


@admin_blueprint.route('/admin')
@login_required
@requires_roles(3)
def admin():
    return render_template('admin/admin.html')


@admin_blueprint.route('/view_all_users', methods=['POST'])
@login_required
@requires_roles(3)
def view_all_users():
    return render_template('admin/admin.html', current_users=User.query.all())


@admin_blueprint.route('/logs', methods=['POST'])
@login_required
@requires_roles(3)
def logs():
    with open("LifeED.log", "r") as f:
        content = f.read().splitlines()[-10:]

    return render_template('admin/admin.html', logs=content)


@admin_blueprint.route('/delete_user', methods=['POST'])
@login_required
@requires_roles(3)
def delete_user():
    user_id = request.form.get('user_id')
    user = User.query.get(user_id)
    if user:
        db.session.delete(user)
        db.session.commit()
        flash('User deleted successfully.', 'success')
    else:
        flash('User not found.', 'danger')
    return redirect(url_for('admin.admin'))

from flask import render_template, Blueprint

userAccount_blueprint = Blueprint('userAccount', __name__, template_folder='templates')


@userAccount_blueprint.route('/profile')
def profile():
    return render_template('users/profile.html', name="PLACEHOLDER")


@userAccount_blueprint.route('/account')
def account():
    return render_template('users/account.html', name="PLACEHOLDER")


@userAccount_blueprint.route('/feed')
def feed():
    return render_template('users/feed.html', name="PLACEHOLDER")


@userAccount_blueprint.route('/register')
def register():
    return render_template('users/register.html', name="PLACEHOLDER")

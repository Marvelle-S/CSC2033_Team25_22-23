from flask import Flask, render_template
import secrets
from flask_sqlalchemy import SQLAlchemy
import os

file_path = os.path.abspath(os.getcwd())+"\\Test_Database.db"

app = Flask(__name__, instance_path='/Users/jennifergrace/PycharmProjects/CSC2033_Team25_22-23/instance')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///../database.sqlite3'

db = SQLAlchemy(app)

app.config['SECRET_KEY'] = secrets.token_hex(16)


# Base Page View
@app.route('/')
def index():
    return render_template('main/index.html')


# preventing unauthorized access
@app.errorhandler(403)
def forbidden(error):
    return render_template('error_pages/403.html'), 403


# preventing forbidden access
@app.errorhandler(403)
def forbidden(error):
    return render_template('error_pages/403.html'), 403


# the requested resource not found
@app.errorhandler(404)
def not_found(error):
    return render_template('error_pages/404.html'), 404


# an unexpected condition was encountered
@app.errorhandler(500)
def internal_error(error):
    return render_template('error_pages/500.html'), 500


# requested service unavailable
@app.errorhandler(503)
def service_unavailable(error):
    return render_template('error_pages/503.html'), 503

from admin.views import admin_blueprint
from userAccount.views import userAccount_blueprint
from mentorAccount.views import mentor_blueprint

app.register_blueprint(admin_blueprint)
app.register_blueprint(userAccount_blueprint)
app.register_blueprint(mentor_blueprint)


if __name__ == '__main__':
    app.run()

from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
import os

file_path = os.path.abspath(os.getcwd())+"\\Test_Database.db"

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///../database.sqlite3'

db = SQLAlchemy(app)


# Base Page View
@app.route('/')
def index():
    return render_template('main/index.html')


# preventing unauthorized access
@app.errorhandler(403)
def forbidden(error):
    return render_template('403.html'), 403


# preventing forbidden access
@app.errorhandler(403)
def forbidden(error):
    return render_template('403.html'), 403


# the requested resource not found
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404


# an unexpected condition was encountered
@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500


# requested service unavailable
@app.errorhandler(503)
def service_unavailable(error):
    return render_template('503.html'), 503


if __name__ == '__main__':
    app.run()

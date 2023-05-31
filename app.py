from flask import Flask, render_template, request, jsonify
import secrets
from flask_sqlalchemy import SQLAlchemy
import os
from database import db
from flask_login import LoginManager, current_user
from functools import wraps
import logging


# Creating a custom filter for logging
class SecurityFilter(logging.Filter):
    def filter(self, record):
        return 'SECURITY' in record.getMessage()


# Configuring and adding file logging to the logger
logger = logging.getLogger()
logger.setLevel(logging.DEBUG)
file_handler = logging.FileHandler('/Users/jennifergrace/PycharmProjects/CSC2033_Team25_22-23_1/LifeED.log', 'a')
file_handler.setLevel(logging.WARNING)
file_handler.addFilter(SecurityFilter())
formatter = logging.Formatter('%(asctime)s : %(message)s', '%m/%d/%Y %I:%M:%S %p')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

# Initialising Flask app and configuring the database in the URI
#app = Flask(__name__)
#app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///../database.sqlite3'
app = Flask(__name__, instance_path='/Users/jennifergrace/PycharmProjects/CSC2033_Team25_22-23_1/instance')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:////Users/jennifergrace/PycharmProjects/CSC2033_Team25_22-23_1/database.sqlite3'
app.config['SECRET_KEY'] = secrets.token_hex(16)
app.config['RECAPTCHA_PUBLIC_KEY'] = '6Lf41H4iAAAAALCDw0esznqOX1-uxAKABhCYQ51_'
app.config['RECAPTCHA_PRIVATE_KEY'] = '6Lf41H4iAAAAALw_t1vVYYcr9fUvBkqR7yjZqCwN'

# Initialising the database
db.init_app(app)


# Decorator function for RBAC
def requires_roles(*roles):
    def wrapper(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            if current_user.UserAccessLevel not in roles:
                return render_template('errors/403.html')

            return f(*args, **kwargs)

        return wrapped

    return wrapper


# Defining a route for home page
@app.route('/')
def index():
    return render_template('main/index.html')


# Handling bad request error
@app.errorhandler(400)
def forbidden(error):
    return render_template('error_pages/400.html'), 400


# Handling unauthorized access error
@app.errorhandler(401)
def forbidden(error):
    return render_template('error_pages/401.html'), 401


# Handling forbidden access error
@app.errorhandler(403)
def forbidden(error):
    return render_template('error_pages/403.html'), 403


# Handling requested resource not found error
@app.errorhandler(404)
def not_found(error):
    return render_template('error_pages/404.html'), 404


# Handling unexpected condition encounter error
@app.errorhandler(500)
def internal_error(error):
    return render_template('error_pages/500.html'), 500


# Handling unavailable requested service error
@app.errorhandler(503)
def service_unavailable(error):
    return render_template('error_pages/503.html'), 503

#gets the raiting from a post request and adds the raiting to the databse
@app.route('/get_rating', methods=['POST'])
def get_rating():
    from database_functions import add_new_raiting
    # Getting the raiting value from the post request
    rating = request.json['rating']
    # Getting the id of the blog from the post request
    blog_id = request.json['blog_id']
    # Adding the raiting to the db
    add_new_raiting(current_user.id,int(rating), blog_id)
    return jsonify({'message': 'Rating submitted successfully'})


if __name__ == '__main__':
    # Registering blueprints for different parts of the application
    from admin.views import admin_blueprint
    from userAccount.views import userAccount_blueprint
    from mentorAccount.views import mentor_blueprint

    app.register_blueprint(admin_blueprint)
    app.register_blueprint(userAccount_blueprint)
    app.register_blueprint(mentor_blueprint)

    # Create an instance of LoginManager
    login_manager = LoginManager()
    # Set the login view to redirect users to the 'userAccount.login' route if they are not authenticated
    login_manager.login_view = 'userAccount.login'
    # Initialize the LoginManager with the Flask app
    login_manager.init_app(app)

    from models import User

    # Define the user loader function for LoginManager
    @login_manager.user_loader
    def load_user(id):
        # Load and return the User object for the given user ID
        return User.query.get(int(id))


    app.run()

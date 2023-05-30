import logging
import bcrypt
from flask import render_template, Blueprint, request, redirect, url_for, flash, session, Markup
from userAccount.forms import RegisterForm, LoginForm
from models import User, Blogs
from database import db
from flask_login import login_user, logout_user, login_required, current_user
from app import requires_roles
from datetime import datetime
from sqlalchemy import desc

userAccount_blueprint = Blueprint('userAccount', __name__, template_folder='templates')


@userAccount_blueprint.route('/profile')
@login_required
def profile():
    # Redirect user to profile page depending on their role
    user_role = current_user.UserAccessLevel
    if user_role == 0:
        return render_template('student/student_profile.html')
    elif user_role == 1:
        mentor_id = current_user.id
        print("Mentor ID:", mentor_id)
        mentor_posts = Blogs.query.filter_by(user_id=mentor_id).all()
        print("Mentor Posts:", mentor_posts)
        return render_template('mentor/mentor_profile.html', mentor_posts=mentor_posts)

    return render_template('users/profile.html', name="PLACEHOLDER")


@userAccount_blueprint.route('/feed')
@login_required
def feed():
    # Retrieve blog posts along with the corresponding user's first name and last name, ordered by entry ID in descending order
    posts = db.session.query(Blogs, User.first_name, User.last_name).join(User).order_by(desc(Blogs.Entry_ID)).all()

    # Render the feed.html template, passing the posts data to the template
    return render_template('users/feed.html', posts=posts)


@userAccount_blueprint.route('/save_post/<int:blog_id>', methods=['GET', 'POST'])
@login_required
def save_post(blog_id):
    # Retrieve the blog post with the given blog_id from the database
    post = Blogs.query.get(blog_id)
    # Add the post to the list of saved posts for the current user
    current_user.saved_posts.append(post)
    # Commit the changes to the database
    db.session.commit()

    # Redirect the user to the profile page
    return redirect(url_for('userAccount.profile'))


@userAccount_blueprint.route('/feed/<topic>')
@login_required
def feed_by_topic(topic):
    # Retrieve blog posts with the given topic, along with the corresponding user's first name and last name
    # Filter the posts based on the topic and order them by entry ID in descending order
    posts = db.session.query(Blogs, User.first_name, User.last_name).join(User).filter(
            Blogs.topic == topic).order_by(desc(Blogs.Entry_ID)).all()
    # Render the feed.html template, passing the posts data to the template
    return render_template('users/feed.html', posts=posts)


@userAccount_blueprint.route('/student_homepage')
@login_required
@requires_roles(0)
def student_homepage():
    return render_template('student/student_homepage.html')


@userAccount_blueprint.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    print(request.form.get('email'))
    print(request.form.get('password'))

    if form.validate_on_submit():

        # Check if user with email already exists
        user = User.query.filter_by(email=form.email.data).first()

        if user:
            flash('Email address already exists')
            return render_template('users/register.html', form=form)

        # Create a new user with form data
        new_user = User(first_name=form.first_name.data,
                        last_name=form.last_name.data,
                        email=form.email.data,
                        UserAccessLevel=form.role.data,
                        password=form.password.data,
                        UserReliability=0.0,
                        UserRating=0.0)

        # Add the new user to the database
        db.session.add(new_user)
        db.session.commit()

        # Log the user registration event
        logging.warning('SECURITY - User registration [%s, %s]',
                        form.email.data,
                        request.remote_addr
                        )

        return redirect(url_for('userAccount.login'))

    return render_template('users/register.html', form=form)


@userAccount_blueprint.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        # Query the user with the provided email from the database
        user = User.query.filter_by(email=form.email.data).first()

        # Check if the user exists or if the password is incorrect
        if not session.get('authentication_attempts'):
            session['authentication_attempts'] = 0

        # Add to authentication attempts if login details are incorrect
        if not user or not bcrypt.checkpw(form.password.data.encode('utf-8'), user.password):
            session['authentication_attempts'] += 1

            if session.get('authentication_attempts') >= 3:
                flash(Markup('Number of incorrect login attempts exceeded. Please click <a href="/reset">here</a> to reset. '))

                return render_template('users/login.html')

            flash('Please check your login details and try again, {} login attempts remaining'.format(3 - session.get('authentication_attempts')))
            return render_template('users/login.html', form=form)
        else:
            login_user(user)
            logging.warning('SECURITY - Log in [%s, %s, %s]',
                            current_user.id,
                            current_user.email,
                            request.remote_addr)
            user.last_login = user.current_login
            user.current_login = datetime.now()

            db.session.add(user)
            db.session.commit()

            # Redirect the user based on their access level
            user_role = current_user.UserAccessLevel
            if user_role == 0:
                return redirect(url_for('userAccount.student_homepage'))
            if user_role == 1:
                return redirect(url_for('mentor.mentor_homepage'))
            if user_role == 3:
                return redirect(url_for('admin.admin'))

            else:
                return redirect(url_for('index'))

    return render_template('users/login.html', form=form)


@userAccount_blueprint.route('/browsetopic')
@login_required
@requires_roles(0)
def browsetopic():
    return render_template('student/browsetopic.html')


@userAccount_blueprint.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))


@userAccount_blueprint.route('/view', methods=['GET', 'POST'])
@login_required
def view():
    blog_id = request.args.get('blog_id')
    blog = Blogs.query.get(blog_id)
    user = User.query.get(blog.user_id)
    return render_template('users/view.html', blog=blog, user=user)


@userAccount_blueprint.route('/reset')
def reset():
    session['authentication_attempts'] = 0
    return redirect(url_for('userAccount.login'))

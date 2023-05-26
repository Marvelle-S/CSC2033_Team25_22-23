from flask import render_template, Blueprint, request, redirect, url_for, flash
from mentorAccount.forms import PostForm, PreviewForm
from flask_login import login_user, logout_user, login_required, current_user
from app import requires_roles
from app import db
from models import Blogs
from database_functions import create_new_blog
import userAccount

mentor_blueprint = Blueprint('mentor', __name__, template_folder='templates')


@mentor_blueprint.route('/create', methods=["POST", "GET"])
@login_required
@requires_roles(1)
def create():
    # t = request.args.get('t')
    # tt = request.args.get('tt')
    # b = request.args.get('b')
    form = PostForm()
    # form.title.data = t
    # form.topic.data = tt
    # form.body.data = b

    if form.validate_on_submit():
        title = request.form.get('title')
        topic = request.form.get('topic')
        body = request.form.get('body')
        return redirect(url_for('mentor.preview_post', title=title, topic=topic, body=body))

    # if form.errors:
    #    form.errors.clear()
    #    for field, errors in form.errors.items():
    #        for error in errors:
    #            print(f"Error in field '{field}': {error}")

    return render_template('mentor/create.html', form=form)


@mentor_blueprint.route('/create_redirect', methods=['GET', 'POST'])
@login_required
@requires_roles(1)
def create_redirect():
    t = request.args.get('t')
    tt = request.args.get('tt')
    b = request.args.get('b')
    form = PostForm()
    form.title.data = t
    form.topic.data = tt
    form.body.data = b

    if form.validate_on_submit():
        title = request.form.get('title')
        topic = request.form.get('topic')
        body = request.form.get('body')
        return redirect(url_for('mentor.preview_post', title=title, topic=topic, body=body))

    if form.errors:
        form.errors.clear()
        for field, errors in form.errors.items():
            for error in errors:
                print(f"Error in field '{field}': {error}")

    return render_template('mentor/create_redirect.html', form=form)


@mentor_blueprint.route('/mentor_homepage')
@login_required
@requires_roles(1)
def mentor_homepage():
    return render_template('mentor/mentor_homepage.html')


@mentor_blueprint.route('/preview', methods=['GET', 'POST'])
def preview_post():
    form = PreviewForm()
    title = request.args.get('title')
    topic = request.args.get('topic')
    body = request.args.get('body')
    if form.validate_on_submit():
        print("Submitted")
        print(f"Topic: {topic}, Body: {body}, Title {title}")
        create_new_blog(body, current_user.id, topic, title)
        return redirect(url_for("mentor.mentor_homepage"))
    if form.errors:
        form.errors.clear()
        for field, errors in form.errors.items():
            for error in errors:
                print(f"Error in field '{field}': {error}")
    print("Not submitted")
    return render_template('mentor/preview.html', title=title, topic=topic, body=body, form=form)

@mentor_blueprint.route('/<int:entry_id>/delete')
@login_required
@requires_roles(3)
def delete(entry_id):
    Blogs.query.filter_by(Entry_ID=entry_id).delete()
    db.session.commit()

    return redirect(url_for('userAccount.feed'))



from flask import render_template, Blueprint, request, redirect, url_for, flash
from mentorAccount.forms import PostForm, PreviewForm
from flask_login import login_user, logout_user, login_required, current_user
from app import requires_roles

mentor_blueprint = Blueprint('mentor', __name__, template_folder='templates')


@mentor_blueprint.route('/create', methods=["POST", "GET"])
def create():
    t = request.args.get('t')
    tt = request.args.get('tt')
    b = request.args.get('b')
    form = PostForm()
    form.title.data = t
    form.topic.data = tt
    form.body.data = b

    if form.validate_on_submit():
        flash("form was valid")
        title = request.form.get('title')
        topic = request.form.get('topic')
        body = request.form.get('body')
        return redirect(url_for('mentor.preview_post', title=title, topic=topic, body=body))

    if form.errors:
        form.errors.clear()
        for field, errors in form.errors.items():
            for error in errors:
                print(f"Error in field '{field}': {error}")

    return render_template('mentor/create.html', t="", tt=0, b="", form=form)


@mentor_blueprint.route('/mentor_homepage')
def mentor_homepage():
    return render_template('mentor/mentor_homepage.html')


@mentor_blueprint.route('/preview', methods=['GET', 'POST'])
def preview_post():
    title = request.args.get('title')
    topic = request.args.get('topic')
    body = request.args.get('body')
    form = PreviewForm()
    return render_template('mentor/preview.html', title=title, topic=topic, body=body)

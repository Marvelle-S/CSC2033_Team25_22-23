from app import db, app
from models import Blogs, User


def create_new_blog(Raw, user_id, topic, title):
    new_post = Blogs(Raw=Raw,
                     user_id=user_id,
                     topic=topic,
                     title=title)
    with app.app_context():
        db.session.add(new_post)
        db.session.commit()

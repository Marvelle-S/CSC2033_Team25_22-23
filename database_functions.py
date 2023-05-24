from app import db, app
from models import Blogs, User

# Function to create a new blog post
def create_new_blog(Raw, user_id, topic, title):
    new_post = Blogs(Raw=Raw,
                     user_id=user_id,
                     topic=topic,
                     title=title,
                     raiting=0,
                     reviews=0)

    # Add new blog post to database
    with app.app_context():
        db.session.add(new_post)
        db.session.commit()

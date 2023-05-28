import json

from app import db, app
from models import Blogs, User
from flask_sqlalchemy import SQLAlchemy


# Function to create a new blog post
def create_new_blog(Raw, user_id, topic, title):
    with app.app_context():
        interactions = [(-1, 0)]
        serialized_data = json.dumps(interactions)
        new_post = Blogs(Raw=Raw,
                         user_id=user_id,
                         topic=topic,
                         title=title,
                         raiting=0,
                         reviews=0,
                         interactions=serialized_data)

        # Add new blog post to database
        db.session.add(new_post)
        db.session.commit()


def set_new_blog_raiting(id):
    with app.app_context():
        # re-calculate blog raiting
        entry = Blogs.query.get(id)
        interactions = json.loads(entry.interactions)
        i = 0
        total = 0

        for interaction in interactions:
            if interaction[0] != -1:
                i += 1
                total += interaction[1]

        entry.reviews = i
        rating = total / i
        rating = round(rating, 1)
        print(rating)
        entry.rating = rating
        db.session.commit()


def add_new_raiting(user_id,review , blog_id, ):
    with app.app_context():
        entry = Blogs.query.get(blog_id)
        interactions = json.loads(entry.interactions)
        user_review = (user_id,review)
        i = 0
        index = 0
        for interaction in interactions:
            if interaction[0] == user_id:
                index = i
            i += 1
        if index != 0:
            interactions[index] = user_review
        else:
            interactions.append(user_review)
        entry.interactions = json.dumps(interactions)
        db.session.commit()
        set_new_blog_raiting(blog_id)


def retreive_raiting_by_id(blog_id):
    rating = 0.0
    review_number = 0
    with app.app_context():
        entry = Blogs.query.get(blog_id)
        rating = entry.rating
        review_number = entry.reviews
    return rating, review_number


def Edit_post(blog_id, title, raw, topic):
    with app.app_context():
        entry = Blogs.query.get(blog_id)
        entry.title = title
        entry.raw = raw
        entry.topic = topic
        db.session.commit()





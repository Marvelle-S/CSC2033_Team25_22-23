import json

from app import db, app
from models import Blogs, User
from flask_sqlalchemy import SQLAlchemy


# Function to create a new blog post
def create_new_blog(Raw, user_id, topic, title):
    # This allows the function to be called from the python console instead of only being usable within app.py runtime
    with app.app_context():
        # creating a list touple that will be stored in the db to represent all of the interactions a post has had from users
        interactions = [(-1, 0)] # the first value is the user_id and the second is the raiting, id -1 is ignored by the system
        serialized_data = json.dumps(interactions) # converting the list into a json string that can be stored in the db
        # Creating a new post object that can be stored in the db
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

# This function will calculate the raiting value of a given post based on the interaction list
def set_new_blog_raiting(id):
    # This allows the function to be called from the python console instead of only being usable within app.py runtime
    with app.app_context():
        # Get the blog object from the db that has a matching id
        entry = Blogs.query.get(id)
        # loading the interactions as a list of touples instad of a json string
        interactions = json.loads(entry.interactions)
        # creating an iterator and total value to be used in the raiting calculation
        i = 0
        total = 0

        for interaction in interactions:
            # add all of the interactions values to the total and keep track of the number of interactions
            if interaction[0] != -1: # This insures that id's of -1 are ignored by the system as this value is used as a filler to ensure that the json object is of the right format
                i += 1
                total += interaction[1]
        # set the number of reviews = to the number of interactions
        entry.reviews = i
        rating = total / i
        # ensuring that all raitings are rouneded to the nearest 1 decimal place
        rating = round(rating, 1)
        print(rating)
        entry.rating = rating
        db.session.commit()

# This adds a new raiting to the interactions list of a given blog post
def add_new_raiting(user_id,review , blog_id, ):
    # This allows the function to be called from the python console instead of only being usable within app.py runtime
    with app.app_context():
        # getting a blog object with the matching id from the db
        entry = Blogs.query.get(blog_id)
        # loading the interactions into a list of touples instead of a json string
        interactions = json.loads(entry.interactions)
        # creating a new raiting touple
        user_review = (user_id,review)
        i = 0
        index = 0
        # this loop checks if the user_id is already in the interaction list
        for interaction in interactions:
            if interaction[0] == user_id: # if the interaction user_id is = to given user id set index to the index of the users interaction touple
                index = i
            i += 1
        if index != 0: # if the user exists in the list
            interactions[index] = user_review # update the interaction
        else:
            interactions.append(user_review) # create a new interaction if the user is not in the list
        entry.interactions = json.dumps(interactions) # convert the list back into a json string and replace the previous list with the new updated one
        db.session.commit()
        set_new_blog_raiting(blog_id) # call the set rating function to re calculate the rating value

# returns the raiting of a given blog post
def retreive_raiting_by_id(blog_id):
    rating = 0.0
    review_number = 0
    # This allows the function to be called from the python console instead of only being usable within app.py runtime
    with app.app_context():
        entry = Blogs.query.get(blog_id) # get a blog object with a matching id
        rating = entry.rating
        review_number = entry.reviews
    return rating, review_number # return the raiting and number of reviews

# edits a blog post in the database
def Edit_post(blog_id, title, raw, topic):
    # This allows the function to be called from the python console instead of only being usable within app.py runtime
    with app.app_context():
        entry = Blogs.query.get(blog_id)
        entry.title = title
        entry.raw = raw
        entry.topic = topic
        db.session.commit() # commit the changes to the database





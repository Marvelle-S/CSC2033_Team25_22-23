from database import db
from app import app
from flask_login import UserMixin
import bcrypt
from datetime import datetime

# Model for representing blog entries
class Blogs(db.Model, UserMixin):
    __tablename__ = 'Blogs'

    # Blog entry fields
    Entry_ID = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    topic = db.Column(db.String(100), nullable=False)
    Raw = db.Column(db.Text, nullable=False)

    # Relationship with user model
    user_id = db.Column(db.Integer, db.ForeignKey('Users.id'))
    user = db.relationship('User', backref=db.backref('blog'))

    # Rating and review fields
    rating = db.Column(db.Float, nullable=False)
    reviews = db.Column(db.Integer, nullable=False)

    interactions = db.Column(db.Text)
    def __init__(self, Raw, user_id, topic,title,raiting,reviews,interactions):
        self.Raw = Raw
        self.user_id = user_id
        self.topic = topic
        self.title = title
        self.rating = raiting
        self.reviews = reviews
        self.interactions = interactions


saved_posts = db.Table(
    'saved_posts',
    db.Column('user_id', db.Integer, db.ForeignKey('Users.id'), primary_key=True),
    db.Column('blog_id', db.Integer, db.ForeignKey('Blogs.Entry_ID'), primary_key=True)
)

# Model for representing user entries
class User(db.Model, UserMixin):
    __tablename__ = 'Users'

    id = db.Column(db.Integer, primary_key=True)

    # User role information
    UserAccessLevel = db.Column(db.Integer, nullable=False)

    # User authentication information
    email = db.Column(db.String(100), nullable=False)
    first_name = db.Column(db.String(100), nullable=False, unique=True)
    last_name = db.Column(db.String(100), nullable=False, unique=True)
    password = db.Column(db.String(100), nullable=False)

    # User Rating Information
    UserReliability = db.Column(db.Float, nullable=False)
    UserRating = db.Column(db.Float, nullable=False)

    # Relationship with saved posts
    saved_posts = db.relationship('Blogs', secondary='saved_posts', backref=db.backref('users'))

    # User event log information
    registered_on = db.Column(db.DateTime, nullable=False)
    current_login = db.Column(db.DateTime, nullable=True)
    last_login = db.Column(db.DateTime, nullable=True)

    def __init__(self, UserAccessLevel, email, first_name, last_name, password, UserReliability, UserRating):
        self.UserAccessLevel = UserAccessLevel
        self.email = email
        self.first_name = first_name
        self.last_name = last_name
        self.password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        self.UserReliability = UserReliability
        self.UserRating = UserRating
        self.registered_on = datetime.now()
        self.current_login = None
        self.last_login = None



# Initialise the database
def init_db():
    with app.app_context():
        db.drop_all()
        db.create_all()

        # Create an admin account
        adminAccount = User(
            UserAccessLevel=3,
            first_name="Admin",
            last_name=" ",
            email="admin@email.com",
            password="Admin123",
            UserReliability=0.0,
            UserRating=0.0
            )

        #adminAccount.password = bcrypt.hashpw(adminAccount.password.encode('utf-8'), bcrypt.gensalt())
        db.session.add(adminAccount)
        db.session.commit()

        import mock_data

        # Create mock users
        users = mock_data.create_mock_users()
        db.session.add_all(users)
        db.session.commit()

        # Create mock blogs
        blogs = mock_data.create_mock_blogs(users)
        db.session.add_all(blogs)
        db.session.commit()



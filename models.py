from database import db
from app import app
from flask_login import UserMixin
import bcrypt
from datetime import datetime
class Blogs(db.Model, UserMixin):
    __tablename__ = 'Blogs'

    Entry_ID = db.Column(db.Integer, primary_key=True)
    Blog_ID = db.Column(db.Integer, nullable=False)
    Blog_Sequence = db.Column(db.Integer, nullable=False)
    Raw = db.Column(db.Text, nullable=False)
    Raw_type = db.Column(db.Integer, nullable=False)

    def __init__(self, Blog_ID, Blog_Sequence, Raw, Raw_type):
        self.Blog_ID = Blog_ID
        self.Blog_Sequence = Blog_Sequence
        self.Raw = Raw
        self.Raw_type = Raw_type

class User(db.Model, UserMixin):
    __tablename__ = 'Users'

    id = db.Column(db.Integer, primary_key=True)

    # User role information
    UserAccessLevel = db.Column(db.Integer, nullable=False)

    # User Auth Information
    email = db.Column(db.String(100), nullable=False)
    first_name = db.Column(db.String(100), nullable=False, unique=True)
    last_name = db.Column(db.String(100), nullable=False, unique=True)
    password = db.Column(db.String(100), nullable=False)

    # User Rating Information
    UserReliability = db.Column(db.Float, nullable=False)
    UserRating = db.Column(db.Float, nullable=False)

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

helping_post = Blogs(
        Blog_ID=0,
        Blog_Sequence=0,
        Raw="This is a default post you shouldn't be able to see this",
        Raw_type=0
    )


def init_db():
    with app.app_context():
        db.drop_all()
        db.create_all()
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
        db.session.add(helping_post)
        db.session.commit()

from app import db, app
from flask_login import UserMixin
import bcrypt
class User(db.Model, UserMixin):
    __tablename = 'Users'

    id = db.Column(db.Integer, primary_key=True)
    UserAccessLevel = db.Column(db.Integer, nullable=False)

    # User Auth Information
    email = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(100), nullable=False, unique=True)
    password = db.Column(db.String(100), nullable=False)

    # User Rating Information
    UserReliability = db.Column(db.Float, nullable=False)
    UserRating = db.Column(db.Float, nullable=False)

    def __init__(self, UserAccessLevel, email, username, password, UserReliability, UserRating):
        self.UserAccessLevel = UserAccessLevel
        self.email = email
        self.username = username
        self.password = password
        self.UserReliability = UserReliability
        self.UserRating = UserRating


def init_db():
    with app.app_context():
        db.drop_all()
        db.create_all()
        adminAccount = User(
            UserAccessLevel=3,
            email="test@email.com",
            username="admin",  # You will need to implement this function to generate a unique username for the user
            password="admin123",
            UserReliability=0.0,  # You can set the user's reliability and rating to default values if desired
            UserRating=0.0
            )
        adminAccount.password = bcrypt.hashpw(adminAccount.password.encode('utf-8'), bcrypt.gensalt())
        db.session.add(adminAccount)
        db.session.commit()

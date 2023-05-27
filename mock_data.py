from models import User, Blogs

# Create mock users
def create_mock_users():
    user1 = User(
        UserAccessLevel=0,
        first_name="John",
        last_name="Doe",
        email="john@email.com",
        password="Password1",
        UserReliability=0.0,
        UserRating=0.0
    )
    user2 = User(
        UserAccessLevel=1,
        first_name="Jane",
        last_name="Smith",
        email="jane@email.com",
        password="Password1",
        UserReliability=0.0,
        UserRating=0.0
    )
    user3 = User(
        UserAccessLevel=1,
        first_name="Michael",
        last_name="Johnson",
        email="michael@email.com",
        password="Password1",
        UserReliability=0.0,
        UserRating=0.0
    )

    return [user1, user2, user3]


# Create mock blogs posts
def create_mock_blogs(users):
    blog1 = Blogs(
        Raw="Mock blog content 1",
        user_id=users[1].id,
        topic="Basic first aid",
        title="Recognizing and Treating Burns: First Aid Tips",
        raiting=4.5,
        reviews=0,
        interactions=' '
    )

    blog2 = Blogs(
        Raw="Mock blog content 2",
        user_id=users[1].id,
        topic="How to do taxes",
        title="A Beginner's Guide to Filing Income Taxes",
        raiting=3.8,
        reviews=0,
        interactions=' '
    )

    blog3 = Blogs(
        Raw="Mock blog content 3",
        user_id=users[2].id,
        topic="Communication",
        title="Effective Communication Skills: Key to Success in Every Aspect of Life",
        raiting=4,
        reviews=0,
        interactions=' '
    )

    blog4 = Blogs(
        Raw="Mock blog content 4",
        user_id=users[2].id,
        topic="Home repair and maintenance",
        title="Essential Home Maintenance Checklist for Every Season",
        raiting=3.5,
        reviews=0,
        interactions=' '
    )

    return [blog1, blog2, blog3, blog4]
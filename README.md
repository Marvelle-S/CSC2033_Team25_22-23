 # LifeED

Team 25 has developed a website, LifeED. This project is aimed to provide a platform for users to upload and access resources for basic life skills.

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Dependencies](#dependencies)
- [Usage](#usage)


## Features
### User Role: Mentor
**1. Creating posts**  
Users who sign in as a mentor can create posts by pasting their html document into the body section of the create form. They can then preview the posts with all images and links rendered properly and choose to edit or submit their posts. Upon submission, the post will go into the users feed.

**2. Editing posts**  
Mentors can also edit their post after submission, by simply clicking on the edit button when viewing their post.

**3.Delete their own posts**  
Mentors are able to delete their own post from their profile page.

### User Role: Student
**1. Browse courses**  
Users who sign in as a student will have the option to browse courses. This will filter out the blog posts on their feed by the topic they are interested in.

**2. View blog posts from their feed**  
Students will also have access to a feed where all blog posts will be displayed, where the newest post will be placed at the top. Upon clicking on the title of a post in their feed, they can view the whole blog post and its content.

**3. Rate posts**  
On the view page, students will also be able to provide their rating (out of 5 stars) for the post. This will help other students to see which posts are helpful and which are not.

**4. Save posts**  
On the feed tab, students will also have the option to save posts. These saved posts will be displayed on their profile for them to go back to when they want.

### User Role: Admin
1. View user logs
2. View security logs
3. Delete any blog posts

## Installation
1. Clone the repository:

   ```bash
   git clone https://github.com/newcastleuniversity-computing/CSC2033_Team25_22-23.git
   
2. Create a virtual environment:
    ```bash
   python -m venv venv
   
3. Activate the virtual environment
* On macOS and Linux
    ```bash
  source venv/bin/activate
  
* On Windows
    ```bash
  venv\Scripts\activate
  
4. Install the project dependencies
    ```bash
    pip install -r requirements.txt
   
## Dependencies
Major dependencies used in this project:
* Python 3.10.0
* Flask 2.3.2
   
## Usage
1. Initialise the database. To do so, type in the following in the Python Console and hit enter after every line.  
```
from database import db
from models import init_db  
init_db()
```

2. Run the `app.py` file
3. Web browser link will pop up in the console. Click on it to view the website.




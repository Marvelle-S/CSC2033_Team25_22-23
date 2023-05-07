from flask import Flask, render_template

app = Flask(__name__)


# Base Page View
@app.route('/')
def index():
    return render_template('main/index.html')


from admin.views import admin_blueprint
from userAccount.views import userAccount_blueprint

app.register_blueprint(admin_blueprint)
app.register_blueprint(userAccount_blueprint)

if __name__ == '__main__':
    app.run()

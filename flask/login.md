```
pip install flask flask-sqlalchemy flask-login pymysql
```
```
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)
```
```
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import (
    LoginManager, login_user, logout_user,
    login_required, current_user
)

from models import db, User

app = Flask(__name__)

app.config["SECRET_KEY"] = "your-secret-key"

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "mysql+pymysql://root:password@localhost/todo"
)

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
```
```
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))
```
```
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if User.query.filter_by(username=username).first():
            flash("Username already exists")
            return redirect(url_for("register"))

        user = User(username=username)
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")
```
```
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("index"))

        flash("Invalid username or password")

    return render_template("login.html")
```
```
@app.route("/logout")
@login_required
def logout():

    logout_user()
    return redirect(url_for("login"))
```
```
@app.route("/")
@login_required
def index():

    tasks = Task.query.all()

    return render_template("index.html", tasks=tasks)
```
```
current_user.id
current_user.username
current_user.is_authenticated
```
```
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

@app.route("/add_task", methods=["POST"])
@login_required
def add():

    title = request.form["title"]

    task = Task(
        title=title,
        user_id=current_user.id
    )

    db.session.add(task)
    db.session.commit()

    return redirect(url_for("index"))

@app.route("/")
@login_required
def index():

    tasks = Task.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template("index.html", tasks=tasks)
```
```
from flask import session

@app.route("/test")
def test():
    session["username"] = "bharath"
    return "Session created"

@app.route("/get")
def get():
    username = session.get("username")
    return f"Hello {username}"

@app.route("/clear")
def clear():
    session.clear()
    return "Session cleared"
```

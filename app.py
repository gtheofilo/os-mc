# Installed Libraries Imports
from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)

# Used for Cookie Signing
app.secret_key = "12412fajfjk3r1"  

# Path of SQLite Database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///subjects.db"
db = SQLAlchemy(app)


# ORM Code
# Defines how our classes, representing data objects are connected to real database tables
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)


class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))


# Handling Routes
@app.route('/')
def index():
    """Handles home page requests."""

    # if "user_id" not in session:
    #     return redirect(url_for("login"))

    available_subjects = Subject.query.all()
    return render_template(
        'subjects.html',
        available_subjects=available_subjects
    )


@app.route('/create_subject', methods=["GET", "POST"])
def create_subject():
    """Handles new subject creation."""

    if 'user_id' not in session:
        return redirect(url_for('login'))


    if request.method == 'POST':
        subject_name = request.form["name"]

        new_subject = Subject(name=subject_name)
        db.session.add(new_subject)
        db.session.commit()

        return redirect(url_for("index"))

    elif request.method == 'GET':
        return render_template("create_subject.html")


@app.errorhandler(404)
def page_not_found(e):
    """Handles 404 errors. Redirects to the index page."""

    return redirect(url_for('index')), 404

    
@app.route('/register', methods=["GET", "POST"])
def register():
    """Handles new user registration."""
    
    if 'user_id' in session:
        return redirect(url_for('index'))


    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        hashed_pw = generate_password_hash(password)

        new_user = User(username=username, password=hashed_pw)
        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")


@app.route('/login', methods=["GET", "POST"])
def login():
    """Handles user login."""

    if 'user_id' in session:
        return redirect(url_for('index'))

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            session["user_id"] = user.id
            return redirect(url_for("index"))
        else:
            return "Invalid credentials"

    return render_template("login.html")


@app.route('/logout')
def logout():
    """Handles user logout."""

    session.pop("user_id", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

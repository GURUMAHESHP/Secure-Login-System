from flask import Flask, render_template, redirect, url_for, session
from database import db
import os


# ==========================================================
# FLASK APPLICATION
# ==========================================================

app = Flask(__name__)

app.config["SECRET_KEY"] = "change-this-to-a-strong-secret-key"


# ==========================================================
# DATABASE CONFIGURATION
# ==========================================================

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

DATABASE_DIR = os.path.join(BASE_DIR, "database")

os.makedirs(DATABASE_DIR, exist_ok=True)

DATABASE_PATH = os.path.join(
    DATABASE_DIR,
    "users.db"
)

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///" + DATABASE_PATH
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


# ==========================================================
# INITIALIZE DATABASE
# ==========================================================

db.init_app(app)


# ==========================================================
# IMPORT MODEL
# ==========================================================

from models import User


# ==========================================================
# HOME
# ==========================================================

@app.route("/")
def home():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


# ==========================================================
# LOGIN PAGE
# ==========================================================

@app.route("/login", methods=["GET"])
def login():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    return render_template("login.html")


# ==========================================================
# REGISTER PAGE
# ==========================================================

@app.route("/register", methods=["GET"])
def register():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    return render_template("register.html")


# ==========================================================
# REGISTER USER
# ==========================================================

@app.route("/register", methods=["POST"])
def register_user():

    from auth import register_user_logic

    return register_user_logic()


# ==========================================================
# LOGIN USER
# ==========================================================

@app.route("/login", methods=["POST"])
def login_user():

    from auth import login_user_logic

    return login_user_logic()


# ==========================================================
# DASHBOARD
# ==========================================================

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        username=session.get("username"),
        email=session.get("email")
    )


# ==========================================================
# LOGOUT
# ==========================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# ==========================================================
# 404 ERROR
# ==========================================================

@app.errorhandler(404)
def page_not_found(error):

    return render_template("404.html"), 404


# ==========================================================
# CREATE DATABASE
# ==========================================================

with app.app_context():
    db.create_all()


# ==========================================================
# RUN APPLICATION
# ==========================================================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
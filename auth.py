from flask import request, redirect, url_for, session, flash
import bcrypt
import re

from database import db
from models import User


# ==========================================================
# PASSWORD VALIDATION
# ==========================================================

def validate_password(password):

    if len(password) < 8:
        return False

    if not re.search(r"[A-Z]", password):
        return False

    if not re.search(r"[a-z]", password):
        return False

    if not re.search(r"[0-9]", password):
        return False

    return True


# ==========================================================
# REGISTER USER LOGIC
# ==========================================================

def register_user_logic():

    username = request.form.get(
        "username",
        ""
    ).strip()

    email = request.form.get(
        "email",
        ""
    ).strip().lower()

    password = request.form.get(
        "password",
        ""
    )

    confirm_password = request.form.get(
        "confirm_password",
        ""
    )


    # ------------------------------------------------------
    # REQUIRED FIELDS
    # ------------------------------------------------------

    if not username or not email or not password:

        flash(
            "All fields are required.",
            "error"
        )

        return redirect(url_for("register"))


    # ------------------------------------------------------
    # USERNAME VALIDATION
    # ------------------------------------------------------

    if len(username) < 3:

        flash(
            "Username must contain at least 3 characters.",
            "error"
        )

        return redirect(url_for("register"))


    if not re.match(
        r"^[A-Za-z0-9_]+$",
        username
    ):

        flash(
            "Username can contain only letters, numbers and underscore.",
            "error"
        )

        return redirect(url_for("register"))


    # ------------------------------------------------------
    # EMAIL VALIDATION
    # ------------------------------------------------------

    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if not re.match(email_pattern, email):

        flash(
            "Please enter a valid email address.",
            "error"
        )

        return redirect(url_for("register"))


    # ------------------------------------------------------
    # PASSWORD VALIDATION
    # ------------------------------------------------------

    if not validate_password(password):

        flash(
            "Password must contain at least 8 characters, "
            "one uppercase letter, one lowercase letter, "
            "and one number.",
            "error"
        )

        return redirect(url_for("register"))


    # ------------------------------------------------------
    # CONFIRM PASSWORD
    # ------------------------------------------------------

    if password != confirm_password:

        flash(
            "Passwords do not match.",
            "error"
        )

        return redirect(url_for("register"))


    # ------------------------------------------------------
    # CHECK USERNAME
    # ------------------------------------------------------

    existing_username = User.query.filter_by(
        username=username
    ).first()

    if existing_username:

        flash(
            "Username already exists.",
            "error"
        )

        return redirect(url_for("register"))


    # ------------------------------------------------------
    # CHECK EMAIL
    # ------------------------------------------------------

    existing_email = User.query.filter_by(
        email=email
    ).first()

    if existing_email:

        flash(
            "Email is already registered.",
            "error"
        )

        return redirect(url_for("register"))


    # ------------------------------------------------------
    # HASH PASSWORD
    # ------------------------------------------------------

    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


    # ------------------------------------------------------
    # CREATE USER
    # ------------------------------------------------------

    user = User(
        username=username,
        email=email,
        password_hash=password_hash
    )


    # ------------------------------------------------------
    # SAVE USER
    # ------------------------------------------------------

    try:

        db.session.add(user)

        db.session.commit()

    except Exception as error:

        db.session.rollback()

        print("Database error:", error)

        flash(
            "Registration failed. Please try again.",
            "error"
        )

        return redirect(url_for("register"))


    # ------------------------------------------------------
    # SUCCESS
    # ------------------------------------------------------

    flash(
        "Registration successful! Please login.",
        "success"
    )

    return redirect(
        url_for("login")
    )


# ==========================================================
# LOGIN USER LOGIC
# ==========================================================

def login_user_logic():

    email = request.form.get(
        "email",
        ""
    ).strip().lower()

    password = request.form.get(
        "password",
        ""
    )


    # ------------------------------------------------------
    # REQUIRED FIELDS
    # ------------------------------------------------------

    if not email or not password:

        flash(
            "Email and password are required.",
            "error"
        )

        return redirect(
            url_for("login")
        )


    # ------------------------------------------------------
    # FIND USER
    # ------------------------------------------------------

    user = User.query.filter_by(
        email=email
    ).first()


    # ------------------------------------------------------
    # VERIFY PASSWORD
    # ------------------------------------------------------

    if user:

        try:

            password_valid = bcrypt.checkpw(
                password.encode("utf-8"),
                user.password_hash.encode("utf-8")
            )

        except Exception as error:

            print(
                "Password verification error:",
                error
            )

            password_valid = False


        if password_valid:

            session.clear()

            session["user_id"] = user.id
            session["username"] = user.username
            session["email"] = user.email

            flash(
                "Login successful!",
                "success"
            )

            return redirect(
                url_for("dashboard")
            )


    # ------------------------------------------------------
    # INVALID LOGIN
    # ------------------------------------------------------

    flash(
        "Invalid email or password.",
        "error"
    )

    return redirect(
        url_for("login")
    )
from flask import Blueprint, request, redirect, url_for, session, flash
from models.user import create_user, authenticate_user

auth_bp = Blueprint("auth", __name__)

# -------------------------------
# Register
# -------------------------------
@auth_bp.route("/register", methods=["POST"])
def register():
    email = request.form.get("email")
    password = request.form.get("password")

    if create_user(email, password):
        flash("Account created successfully. Please login.", "success")
        return redirect(url_for("login_page"))
    else:
        flash("User already exists. Please login.", "error")
        return redirect(url_for("register_page"))

# -------------------------------
# Login
# -------------------------------
@auth_bp.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    password = request.form.get("password")

    if authenticate_user(email, password):
        session["user"] = email
        flash("Login successful!", "success")
        return redirect(url_for("predict.predict"))
    else:
        flash("Invalid email or password.", "error")
        return redirect(url_for("login_page"))

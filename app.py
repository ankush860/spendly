import os
import sqlite3
from flask import (Flask, render_template, request, redirect, url_for,
                   session, flash)
from database.db import get_db, get_user_by_email, init_db, seed_db
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Secret key for session management

# Initialize database on app startup
with app.app_context():
    init_db()
    seed_db()


# ------------------------------------------------------------------ #
# Routes                                                              #
# ------------------------------------------------------------------ #

@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if "user_id" in session:
        return redirect(url_for("landing"))

    error = None
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        if not name or not email or not password:
            error = "All fields are required"
        elif password != confirm_password:
            error = "Passwords do not match"
        else:
            db = get_db()
            cursor = db.cursor()
            try:
                hashed_password = generate_password_hash(password)
                cursor.execute(
                    "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                    (name, email, hashed_password)
                )
                db.commit()
                return redirect(url_for("login"))
            except sqlite3.IntegrityError:
                error = "Email already registered"
            finally:
                db.close()

    return render_template("register.html", error=error)


@app.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect(url_for("landing"))

    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if not email or not password:
            flash("Email and password are required.", "error")
            return redirect(url_for("login"))

        user = get_user_by_email(email)
        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["name"] = user["name"]
            return redirect(url_for("landing"))
        else:
            flash("Invalid email or password.", "error")
            return redirect(url_for("login"))

    return render_template("login.html")


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


# ------------------------------------------------------------------ #
# Placeholder routes — students will implement these                  #
# ------------------------------------------------------------------ #

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("landing"))


@app.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect(url_for("login"))

    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM expenses WHERE user_id = ?",
        (session["user_id"],)
    )
    expenses = cursor.fetchall()
    db.close()

    return render_template("profile.html", name=session.get("name"), expenses=expenses)


@app.route("/expenses/add", methods=["GET", "POST"])
def add_expense():
    if "user_id" not in session:
        return redirect(url_for("login"))

    error = None
    if request.method == "POST":
        description = request.form.get("description")
        amount = request.form.get("amount")
        date = request.form.get("date")
        category = request.form.get("category", "Other")

        if not description or not amount or not date:
            error = "All fields are required"
        else:
            db = get_db()
            cursor = db.cursor()
            cursor.execute(
                "INSERT INTO expenses (user_id, amount, description, date, category) VALUES (?, ?, ?, ?, ?)",
                (session["user_id"], float(amount), description, date, category)
            )
            db.commit()
            db.close()
            return redirect(url_for("profile"))

    return render_template("add_expense.html", error=error)


@app.route("/expenses/<int:id>/edit", methods=["GET", "POST"])
def edit_expense(id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM expenses WHERE id = ? AND user_id = ?",
        (id, session["user_id"])
    )
    expense = cursor.fetchone()

    if not expense:
        db.close()
        return "Expense not found", 404

    error = None
    if request.method == "POST":
        description = request.form.get("description")
        amount = request.form.get("amount")
        date = request.form.get("date")
        category = request.form.get("category", "Other")

        if not description or not amount or not date:
            error = "All fields are required"
        else:
            cursor.execute(
                "UPDATE expenses SET amount = ?, description = ?, date = ?, category = ? WHERE id = ?",
                (float(amount), description, date, category, id)
            )
            db.commit()
            db.close()
            return redirect(url_for("profile"))

    db.close()
    return render_template("edit_expense.html", expense=expense, error=error)


@app.route("/expenses/<int:id>/delete")
def delete_expense(id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "DELETE FROM expenses WHERE id = ? AND user_id = ?",
        (id, session["user_id"])
    )
    db.commit()
    db.close()

    return redirect(url_for("profile"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
import sqlite3
import os
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
from helpers import login_required

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")

def get_db():
    db = sqlite3.connect("attendance.db")
    db.row_factory = sqlite3.Row
    return db

@app.route("/")
@login_required
def index():    
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
         
        if not username or not password:
            return "Username and password are required"

        hashed = generate_password_hash(password)

        db = get_db()

        try:
            db.execute(
                "INSERT INTO users (username, hash) VALUES (?, ?)",
                (username, hashed)
            )
            db.commit()
            return redirect("/login")
        except sqlite3.IntegrityError:
            return "Username already exists"

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # 1.Check if the fields are empty.
        if not username or not password:
            return "Username and password are required"

        # 2.Find the user in the database.
        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        # 3. Check if the user exists and if the password is correct.
        if user is None or not check_password_hash(user["hash"], password):
            return "Invalid username or password"

        # 4. Store the user in the session and redirect to the home page.
        session["user_id"] = user["id"]
        return redirect("/")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
    
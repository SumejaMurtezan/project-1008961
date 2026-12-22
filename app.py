import sqlite3
import os
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")

def get_db():
    db = sqlite3.connect("attendance.db")
    db.row_factory = sqlite3.Row
    return db

@app.route("/")
def index():    
    return "Class Attendance System"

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

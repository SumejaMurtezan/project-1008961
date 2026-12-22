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


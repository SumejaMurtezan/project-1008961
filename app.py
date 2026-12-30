import sqlite3
import os
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
from helpers import login_required, calculate_percentage, needs_warning, sort_by_percentage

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
            return render_template("error.html", message="Username and password are required")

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
            return render_template("error.html", message="Username already exists")
        finally:
            db.close()

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # 1.Check if the fields are empty.
        if not username or not password:
            return render_template("error.html", message="Username and password are required")

        # 2.Find the user in the database.
        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        # 3. Check if the user exists and if the password is correct.
        if user is None or not check_password_hash(user["hash"], password):
            return render_template("error.html", message="Invalid username or password")

        # 4. Store the user in the session and redirect to the home page.
        session["user_id"] = user["id"]
        return redirect("/")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
    

@app.route("/students/new", methods=["GET", "POST"])
@login_required
def new_student():
    if request.method == "POST":
        student_number = request.form.get("student_number","").strip()
        full_name = request.form.get("full_name","").strip()

       # 1. Check that both fields are filled
        if not student_number or not full_name:
            return render_template("error.html", message="Both fields are required")

        # 2. Add student to the database
        db = get_db()

        try:
            db.execute(
                "INSERT INTO students (user_id, student_number, full_name) VALUES (?, ?, ?)",
                (session["user_id"], student_number, full_name)
            )
            db.commit()

        except sqlite3.IntegrityError:
            return render_template("error.html", message="Student number already exists")
        finally:
            db.close()
        # 3. Redirect to the student list.
        return redirect("/students")

    return render_template("new_student.html")


@app.route("/students")
@login_required
def students():
    db = get_db()

    # Select only the students that belong to the logged-in teacher
    rows = db.execute(
        "SELECT * FROM students WHERE user_id = ?",
        (session["user_id"],)
    ).fetchall()

    return render_template("students.html", students=rows)


@app.route("/students/<int:student_id>/edit", methods=["GET", "POST"])
@login_required
def edit_student(student_id):
    db = get_db()
    student = db.execute(
        "SELECT * FROM students WHERE id = ? AND user_id = ?",
        (student_id, session["user_id"])
    ).fetchone()
    if student is None:
        return render_template("error.html", message="Student not found")

    if request.method == "POST":
        student_number = request.form.get("student_number","").strip()
        full_name = request.form.get("full_name","").strip()

        if not student_number or not full_name:
            return render_template("error.html", message="Both fields are required")
        try:
            db.execute(
                "UPDATE students SET student_number = ?, full_name = ? WHERE id = ? AND user_id = ?",
                (student_number, full_name, student_id, session["user_id"])
            )
            db.commit()
        except sqlite3.IntegrityError:
            return render_template("error.html", message="Student number already exists")
        finally:
            db.close()
        return redirect("/students")


    return render_template("edit_student.html", student=student)

@app.route("/students/<int:student_id>/delete", methods=["POST"])
@login_required
def delete_student(student_id):
    db = get_db()
    # Delete the attendance records of this student first
    db.execute(
        "DELETE FROM attendance WHERE student_id IN (SELECT id FROM students WHERE id = ? AND user_id = ?)",
        (student_id, session["user_id"])
    )
    # Then delete the student
    db.execute(
        "DELETE FROM students WHERE id = ? AND user_id = ?",
        (student_id, session["user_id"])
    )
    db.commit()
    db.close()
    return redirect("/students")

@app.route("/sessions/new", methods=["GET", "POST"])
@login_required
def new_session():
    if request.method == "POST":
        title = request.form.get("title","").strip()
        session_date = request.form.get("session_date","").strip()
        # 1. Check that both fields are filled
        if not title or not session_date:
            return render_template("error.html", message="Both fields are required")

        # 2 Add session to the database
        db = get_db()
        db.execute(
            "INSERT INTO sessions (user_id, title, session_date) VALUES (?, ?, ?)",
            (session["user_id"], title, session_date)
        )
        db.commit()
        db.close()
        # 3. Redirect to the session list.

        return redirect("/sessions")

    return render_template("new_session.html")

@app.route("/sessions")
@login_required
def sessions():
    db = get_db()

    # Select only the sessions that belong to the logged-in teacher
    rows = db.execute(
        "SELECT * FROM sessions WHERE user_id = ? ORDER BY session_date DESC",
        (session["user_id"],)
    ).fetchall()

    return render_template("sessions.html", sessions=rows)

@app.route("/attendance/<int:session_id>", methods=["GET", "POST"])
@login_required
def attendance(session_id):
    db = get_db()
    # 1 Find the class session of the logged-in teacher
    class_session = db.execute(
        "SELECT * FROM sessions WHERE id = ? AND user_id = ?",
        (session_id, session["user_id"])
    ).fetchone()
    if class_session is None:
        return render_template("error.html", message="Session not found")
    # 2 Get all students of the logged-in teacher
    students = db.execute(
        "SELECT * FROM students WHERE user_id = ?",
        (session["user_id"],)
    ).fetchall()

    # 3. Save who attended
    if request.method == "POST":
        present_ids = request.form.getlist("present")

        for student in students:
            if str(student["id"]) in present_ids:
                attended = 1            
            else:
                attended = 0

            db.execute(
                "INSERT OR REPLACE INTO attendance (student_id, session_id, attended) VALUES (?, ?, ?)",
                (student["id"], session_id, attended)
            )

        db.commit()
        db.close()
        return redirect("/sessions")

    # 4. Find who is already marked as present
    rows = db.execute(
        "SELECT student_id FROM attendance WHERE session_id = ? AND attended = 1",
        (session_id,)
    ).fetchall()

    already_present = []
    for row in rows:
        already_present.append(row["student_id"])

    return render_template("attendance.html", class_session=class_session, students=students, already_present=already_present)

@app.route("/summary")
@login_required
def summary():
    db = get_db()

    # 1. Count the sessions and attended sessions of each student
    rows = db.execute(
        """
        SELECT students.student_number, students.full_name,
               COUNT(attendance.id) AS total,
               SUM(attendance.attended) AS attended
        FROM students
        LEFT JOIN attendance ON attendance.student_id = students.id
        WHERE students.user_id = ?
        GROUP BY students.id
        """,
        (session["user_id"],)
    ).fetchall()
    db.close()

    # 2. Calculate the percentage of each student
    results = []
    for row in rows:
        total = row["total"]
        attended = row["attended"] or 0
        percentage = calculate_percentage(attended, total)

        results.append({
            "student_number": row["student_number"],
            "full_name": row["full_name"],
            "attended": attended,
            "total": total,
            "percentage": percentage,
            "warning": total > 0 and needs_warning(percentage)
        })

    # 3. Sort the students from the lowest to the highest percentage
    results = sort_by_percentage(results)

    return render_template("summary.html", results=results)

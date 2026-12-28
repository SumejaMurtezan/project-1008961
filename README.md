# Class Attendance System
Sumeja Murtezan, 1008961

## Description

This application checks whether students attend classes or not.
Attendance is very important for course credit and points, so the application helps us keep track of it.
Teachers will use it.
It calculates each student's attendance percentage and shows a warning if it is below 70%.

## Database

- users: Login details of teachers (username, password hash).
- students: Stores student details (student number, full name, user ID).
- sessions: Stores session details (title, date, user ID).
- attendance: Records student attendance (student ID, session ID, whether the student attended).

Each student and session belongs to a teacher through `user_id`. The attendance table links a student to a session.

## Routes

- `/` (GET): display the main dashboard or landing page.
- `/register` (GET, POST): shows the registration form and creates a teacher account.
- `/login` (GET, POST): display the login form and authenticate an existing teacher account.
- `/logout` (GET): end the current session and log the user out.
- `/students` (GET): list all students enrolled in the teacher's classes.
- `/students/new` (GET, POST): display the add-student form and save a new student record.
- `/students/<id>/edit` (GET, POST): edit a student's details.
- `/students/<id>/delete` (POST): delete a student.
- `/sessions` (GET): list all class sessions, newest first.
- `/sessions/new` (GET, POST): display the add-session form and save a new session.
- `/attendance/<session_id>` (GET, POST): shows all students for a session and saves who attended.
- `/summary` (GET): shows each student's attendance percentage and a warning below 70%.

## Page sketches

- Login page: username and password fields and a Login button.
- Students page: table with student number and full name, plus Edit and Delete buttons and an Add Student button.
- Attendance page: list of students for one class session, with a Present/Absent choice next to each student and a Save button.
- Summary page: each student's attendance percentage, with a red warning for anyone under 70%.

## How to run
First open the project in vs code and open the terminal.
Install the required packages: `pip install -r requirements.txt`. 
Create the database (first time only) `python -c "import sqlite3; sqlite3.connect('attendance.db').executescript(open('schema.sql').read())"`
Start the application with `python -m flask run` and open http://127.0.0.1:5000 in chrome and register a new account.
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

## How to run
First open the project in vs code and open the terminal.
Install the required packages: `pip install -r requirements.txt`. 
Create the database (first time only) `python -c "import sqlite3; sqlite3.connect('attendance.db').executescript(open('schema.sql').read())"`
Start the application with `python -m flask run` and open http://127.0.0.1:5000 in chrome and register a new account.

## Files

- `app.py`: Contains the main code of the project. It has routes for login, register, adding students, editing and deleting students, and attendance.
- `helpers.py`: Contains the functions I created for the project.
  - `login_required` checks if the user is logged in.
  - `calculate_percentage` calculates how much attendance a student has.
  - `needs_warning` checks if a student's attendance is below 70%.
  - `sort_by_percentage` sorts the students by their attendance percentage.
- `schema.sql`: Creates the database tables.
- `templates/`: Contains all the HTML pages. `layout.html` has the main layout and navigation bar used on the other pages.
- `static/styles.css`: Contains the CSS code for the colours, buttons, tables, forms, and general design of the website.
- `static/search.js`: Makes it possible to search and filter students while typing.
- `requirements.txt`: Contains the Python packages needed to run the project.
- `AI_Log.md`: Contains information about how I used AI during the project and what I changed by myself.

## Design decisions

I made a separate `attendance` table because one student can have attendance records for many different dates. This makes it easier to save and manage attendance.
The student number is unique for each teacher. This means that two teachers can have students with the same student number.
I chose selection sort because it was one of the sorting methods I learned and wanted to use it in my project. It finds the student with the lowest attendance percentage and moves them to the correct position. It continues until all students are sorted.
The warning limit is 70% because I wanted the system to show a warning when a student's attendance goes below this percentage.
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

- `app.py`: Contains the main code of the project. It has the routes for register, login, students, class sessions, attendance and the summary.
- `helpers.py`: Contains the helper functions of the project.
  - `login_required` checks if the user is logged in. It is based on CS50 Finance.
  - `calculate_percentage` calculates the attendance percentage of a student.
  - `needs_warning` checks if the percentage is below 70%.
  - `sort_by_percentage` sorts the students by their percentage.
- `schema.sql`: Creates the database tables.
- `templates/`: Contains all the HTML pages. `layout.html` has the navigation bar that the other pages use.
- `static/styles.css`: Contains the colours, buttons, tables, forms and the design for phones.
- `static/search.js`: Filters the students while the user is typing.
- `requirements.txt`: Contains the packages needed to run the project.
- `AI_Log.md`: Shows how I used AI and what I changed myself.

## Design decisions

I made a separate `attendance` table because one student can have attendance for many class sessions. This makes it easier to save and manage.
The student number is unique for each teacher, so two teachers can have the same student, but one teacher cannot add the same student twice.
I chose selection sort because it was one of the sorting methods I learned. It finds the student with the lowest percentage and puts them first. Then it does the same with the rest, until all students are sorted.
The warning limit is 70% because our university requires 70% attendance. I also think that a student who misses more than 30% of the classes needs a warning.

## Demo video
 https://youtu.be/VuPdd-EmV50
 
from functools import wraps
from flask import redirect, session


# Based on the login_required decorator from CS50 Finance
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function

def calculate_percentage(attended, total):
    # Avoid dividing by zero when there are no sessions yet
    if total == 0:
        return 0
    return round(attended / total * 100)

def needs_warning(percentage):
    return percentage < 70
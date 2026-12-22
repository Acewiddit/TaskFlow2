
import os
import secrets
import sqlite3

from functools import wraps
from datetime import date

from flask import (
    Flask, render_template, request,
    redirect, url_for, abort, session
)

from flask_wtf.csrf import CSRFProtect

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from database import (
    get_db_connection,
    init_db,
    init_users_table
)


app = Flask(__name__)

# Application security configuration
app.config["SECRET_KEY"] = (
    os.environ.get("SECRET_KEY") or secrets.token_hex(32)
)

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

app.config["SESSION_COOKIE_SECURE"] = (
    os.environ.get("HTTPS_ONLY") == "1"
)

# Enable CSRF protection
csrf = CSRFProtect(app)

# Initialise database tables
init_db()
init_users_table()


# Require users to log in
def login_required(view):

    @wraps(view)
    def wrapped_view(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("login"))

        return view(*args, **kwargs)

    return wrapped_view


# Register a new user
@app.route("/register", methods=["GET", "POST"])
def register():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        username = request.form.get(
            "username", ""
        ).strip().lower()

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get("password", "")

        confirm_password = request.form.get(
            "confirm_password", ""
        )

        if not 3 <= len(username) <= 30:
            return render_template(
                "register.html",
                error="Username must contain 3–30 characters."
            )

        if "@" not in email or len(email) > 254:
            return render_template(
                "register.html",
                error="Enter a valid email address."
            )

        if not 8 <= len(password) <= 128:
            return render_template(
                "register.html",
                error="Password must contain 8–128 characters."
            )

        if password != confirm_password:
            return render_template(
                "register.html",
                error="Passwords do not match."
            )

        password_hash = generate_password_hash(password)

        conn = get_db_connection()

        try:

            conn.execute("""
                INSERT INTO users
                (username, email, password_hash)
                VALUES (?, ?, ?)
            """, (
                username,
                email,
                password_hash
            ))

            conn.commit()

        except sqlite3.IntegrityError:

            return render_template(
                "register.html",
                error="Username or email already exists."
            )

        finally:

            conn.close()

        return redirect(url_for("login"))

    return render_template("register.html")


# User login
@app.route("/login", methods=["GET", "POST"])
def login():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        username = request.form.get(
            "username", ""
        ).strip().lower()

        password = request.form.get("password", "")

        conn = get_db_connection()

        user = conn.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        conn.close()

        if user is None or not check_password_hash(
            user["password_hash"], password
        ):

            return render_template(
                "login.html",
                error="Invalid username or password."
            )

        # Clear previous session data
        session.clear()

        session["user_id"] = user["id"]
        session["username"] = user["username"]

        return redirect(url_for("dashboard"))

    return render_template("login.html")


# User logout
@app.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()

    return redirect(url_for("login"))


# Display the shared dashboard
@app.route("/")
@login_required
def dashboard():

    conn = get_db_connection()

    tasks = conn.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    ).fetchall()

    conn.close()

    todo_tasks = [
        task for task in tasks
        if task["status"] == "To Do"
    ]

    in_progress_tasks = [
        task for task in tasks
        if task["status"] == "In Progress"
    ]

    completed_tasks = [
        task for task in tasks
        if task["status"] == "Completed"
    ]

    return render_template(
        "index.html",
        tasks=tasks,
        total_tasks=len(tasks),
        todo_count=len(todo_tasks),
        in_progress_count=len(in_progress_tasks),
        completed_count=len(completed_tasks),
        todo_tasks=todo_tasks,
        in_progress_tasks=in_progress_tasks,
        completed_tasks=completed_tasks
    )


# Validate task form data
def validate_task():

    title = request.form.get("title", "").strip()

    description = request.form.get(
        "description", ""
    ).strip()

    assigned_to = request.form.get(
        "assigned_to", ""
    ).strip()

    priority = request.form.get("priority", "Medium")
    status = request.form.get("status", "To Do")
    due_date = request.form.get("due_date", "")

    if not title or len(title) > 150:
        abort(400, description="A valid task title is required.")

    if priority not in ["Low", "Medium", "High"]:
        abort(400, description="Invalid priority.")

    if status not in ["To Do", "In Progress", "Completed"]:
        abort(400, description="Invalid status.")

    if due_date:
        try:
            date.fromisoformat(due_date)
        except ValueError:
            abort(400, description="Invalid due date.")

    return (
        title,
        description,
        assigned_to,
        priority,
        status,
        due_date
    )


# Create a new task
@app.route("/add", methods=["GET", "POST"])
@login_required
def add_task():

    if request.method == "POST":

        task_data = validate_task()

        conn = get_db_connection()

        conn.execute("""
            INSERT INTO tasks
            (title, description, assigned_to,
             priority, status, due_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, task_data)

        conn.commit()
        conn.close()

        return redirect(url_for("dashboard"))

    return render_template("add_task.html")


# Edit an existing task
@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
@login_required
def edit_task(task_id):

    conn = get_db_connection()

    task = conn.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    ).fetchone()

    conn.close()

    if task is None:
        abort(404)

    if request.method == "POST":

        task_data = validate_task()

        conn = get_db_connection()

        conn.execute("""
            UPDATE tasks
            SET title = ?,
                description = ?,
                assigned_to = ?,
                priority = ?,
                status = ?,
                due_date = ?
            WHERE id = ?
        """, task_data + (task_id,))

        conn.commit()
        conn.close()

        return redirect(url_for("dashboard"))

    return render_template(
        "edit_task.html",
        task=task
    )


# Delete an existing task
@app.route("/delete/<int:task_id>", methods=["POST"])
@login_required
def delete_task(task_id):

    conn = get_db_connection()

    result = conn.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    if result.rowcount == 0:

        conn.close()
        abort(404)

    conn.commit()
    conn.close()

    return redirect(url_for("dashboard"))


# Start the application
if __name__ == "__main__":

    app.run(debug=False)

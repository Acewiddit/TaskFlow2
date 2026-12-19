
from flask import Flask, render_template, request, redirect, url_for
from database import get_db_connection, init_db

app = Flask(__name__)

# Initialise the database
init_db()


# Display the dashboard
@app.route("/")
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


# Create a new task
@app.route("/add", methods=["GET", "POST"])
def add_task():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        assigned_to = request.form.get("assigned_to", "").strip()
        priority = request.form.get("priority", "Medium")
        status = request.form.get("status", "To Do")
        due_date = request.form.get("due_date", "")

        # Validate user input
        if not title or len(title) > 150:
            return "A valid task title is required.", 400

        if priority not in ["Low", "Medium", "High"]:
            return "Invalid priority.", 400

        if status not in ["To Do", "In Progress", "Completed"]:
            return "Invalid status.", 400

        conn = get_db_connection()

        conn.execute("""
            INSERT INTO tasks
            (title, description, assigned_to,
             priority, status, due_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            title,
            description,
            assigned_to,
            priority,
            status,
            due_date
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("dashboard"))

    return render_template("add_task.html")


# Start the Flask development server
if __name__ == "__main__":
    app.run(debug=True)


from flask import (
    Flask, render_template, request,
    redirect, url_for, abort
)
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


# Edit an existing task
@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):

    conn = get_db_connection()

    task = conn.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    ).fetchone()

    if task is None:
        conn.close()
        abort(404)

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        assigned_to = request.form.get("assigned_to", "").strip()
        priority = request.form.get("priority", "Medium")
        status = request.form.get("status", "To Do")
        due_date = request.form.get("due_date", "")

        if not title or len(title) > 150:
            conn.close()
            return "A valid task title is required.", 400

        if priority not in ["Low", "Medium", "High"]:
            conn.close()
            return "Invalid priority.", 400

        if status not in ["To Do", "In Progress", "Completed"]:
            conn.close()
            return "Invalid status.", 400

        conn.execute("""
            UPDATE tasks
            SET title = ?,
                description = ?,
                assigned_to = ?,
                priority = ?,
                status = ?,
                due_date = ?
            WHERE id = ?
        """, (
            title,
            description,
            assigned_to,
            priority,
            status,
            due_date,
            task_id
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("dashboard"))

    conn.close()

    return render_template(
        "edit_task.html",
        task=task
    )


# Delete an existing task
@app.route("/delete/<int:task_id>", methods=["POST"])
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


# Start the Flask development server
if __name__ == "__main__":
    app.run(debug=True)

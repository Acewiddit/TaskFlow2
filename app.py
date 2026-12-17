from flask import Flask, render_template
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

    # Organise tasks by status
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


# Start the Flask development server
if __name__ == "__main__":
    app.run(debug=True)

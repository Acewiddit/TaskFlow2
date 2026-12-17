from database import get_db_connection, init_db

# Ensure the database table exists
init_db()

conn = get_db_connection()

# Insert a sample task if it does not already exist
conn.execute("""
    INSERT INTO tasks
    (title, description, assigned_to, priority, status, due_date)
    SELECT ?, ?, ?, ?, ?, ?
    WHERE NOT EXISTS (
        SELECT 1 FROM tasks WHERE title = ?
    )
""", (
    "Design login page",
    "Create the user login interface",
    "Test User",
    "High",
    "To Do",
    "2026-12-31",
    "Design login page"
))

conn.commit()

# Retrieve stored tasks
tasks = conn.execute("SELECT * FROM tasks").fetchall()

for task in tasks:
    print(dict(task))

conn.close()

print("Database test completed successfully.")

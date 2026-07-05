"""
WM-03: Task & Attendance Management System
WWise Workplace Module - NQF Level 4
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import hashlib
import os
from datetime import date, datetime

app = Flask(__name__)
app.secret_key = "wwise_secret_key_2024"

DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")


# ─────────────────────────────────────────────
# DATABASE SETUP
# ─────────────────────────────────────────────

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            description TEXT,
            due_date TEXT,
            completed INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            checked_in INTEGER DEFAULT 1,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Seed default users
    admin_pw = hash_password("admin123")
    user_pw = hash_password("user123")

    c.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)",
              ("admin", admin_pw, "admin"))
    c.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)",
              ("user1", user_pw, "user"))

    conn.commit()
    conn.close()


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in first.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated


def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if session.get("role") != "admin":
            flash("Admin access required.", "danger")
            return redirect(url_for("dashboard"))
        return f(*args, **kwargs)
    return decorated


# ─────────────────────────────────────────────
# AUTH ROUTES
# ─────────────────────────────────────────────

@app.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = hash_password(request.form["password"])

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        ).fetchone()
        conn.close()

        if user:
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            flash(f"Welcome back, {user['username']}!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid username or password.", "danger")

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = hash_password(request.form["password"])

        try:
            conn = get_db()
            conn.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )
            conn.commit()
            conn.close()
            flash("Account created! Please log in.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("Username already taken. Try another.", "danger")

    return render_template("register.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("login"))


# ─────────────────────────────────────────────
# DASHBOARD
# ─────────────────────────────────────────────

@app.route("/dashboard")
@login_required
def dashboard():
    conn = get_db()
    user_id = session["user_id"]

    tasks = conn.execute(
        "SELECT * FROM tasks WHERE user_id=? ORDER BY completed, due_date",
        (user_id,)
    ).fetchall()

    today = date.today().isoformat()
    attended_today = conn.execute(
        "SELECT * FROM attendance WHERE user_id=? AND date=?",
        (user_id, today)
    ).fetchone()

    stats = {
        "total": len(tasks),
        "completed": sum(1 for t in tasks if t["completed"]),
        "pending": sum(1 for t in tasks if not t["completed"]),
    }

    conn.close()
    return render_template("dashboard.html", tasks=tasks, attended_today=attended_today, stats=stats, today=today)


# ─────────────────────────────────────────────
# TASKS
# ─────────────────────────────────────────────

@app.route("/tasks/add", methods=["GET", "POST"])
@login_required
def add_task():
    if request.method == "POST":
        title = request.form["title"].strip()
        description = request.form.get("description", "").strip()
        due_date = request.form.get("due_date", "")

        conn = get_db()
        conn.execute(
            "INSERT INTO tasks (user_id, title, description, due_date) VALUES (?, ?, ?, ?)",
            (session["user_id"], title, description, due_date)
        )
        conn.commit()
        conn.close()
        flash("Task added successfully!", "success")
        return redirect(url_for("dashboard"))

    return render_template("add_task.html")


@app.route("/tasks/complete/<int:task_id>")
@login_required
def complete_task(task_id):
    conn = get_db()
    conn.execute(
        "UPDATE tasks SET completed=1 WHERE id=? AND user_id=?",
        (task_id, session["user_id"])
    )
    conn.commit()
    conn.close()
    flash("Task marked as complete!", "success")
    return redirect(url_for("dashboard"))


@app.route("/tasks/delete/<int:task_id>")
@login_required
def delete_task(task_id):
    conn = get_db()
    conn.execute(
        "DELETE FROM tasks WHERE id=? AND user_id=?",
        (task_id, session["user_id"])
    )
    conn.commit()
    conn.close()
    flash("Task deleted.", "info")
    return redirect(url_for("dashboard"))


# ─────────────────────────────────────────────
# ATTENDANCE
# ─────────────────────────────────────────────

@app.route("/attendance/mark")
@login_required
def mark_attendance():
    today = date.today().isoformat()
    user_id = session["user_id"]

    conn = get_db()
    existing = conn.execute(
        "SELECT * FROM attendance WHERE user_id=? AND date=?",
        (user_id, today)
    ).fetchone()

    if not existing:
        conn.execute(
            "INSERT INTO attendance (user_id, date) VALUES (?, ?)",
            (user_id, today)
        )
        conn.commit()
        flash("Attendance marked for today!", "success")
    else:
        flash("You already marked attendance today.", "info")

    conn.close()
    return redirect(url_for("dashboard"))


# ─────────────────────────────────────────────
# ADMIN
# ─────────────────────────────────────────────

@app.route("/admin")
@login_required
@admin_required
def admin_panel():
    conn = get_db()
    today = date.today().isoformat()

    users = conn.execute("SELECT * FROM users").fetchall()
    all_tasks = conn.execute(
        "SELECT tasks.*, users.username FROM tasks JOIN users ON tasks.user_id=users.id ORDER BY tasks.created_at DESC"
    ).fetchall()
    attendance = conn.execute(
        "SELECT attendance.*, users.username FROM attendance JOIN users ON attendance.user_id=users.id WHERE attendance.date=? ORDER BY attendance.timestamp",
        (today,)
    ).fetchall()

    stats = {
        "total_users": len(users),
        "total_tasks": len(all_tasks),
        "completed_tasks": sum(1 for t in all_tasks if t["completed"]),
        "present_today": len(attendance),
    }

    conn.close()
    return render_template("admin.html", users=users, all_tasks=all_tasks, attendance=attendance, stats=stats, today=today)


# ─────────────────────────────────────────────
# RUN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    init_db()
    print("✅ Database initialised.")
    print("🚀 App running at http://127.0.0.1:5000")
    app.run(debug=True)

from helpers import login_required
from flask import Flask, render_template, request, redirect, session, flash 
from flask_session import Session
from cs50 import SQL
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)

app.secret_key = "studyverse_secret"
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db=SQL("sqlite:///studyverse.db")

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    session.clear()

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        rows = db.execute(
            "SELECT * FROM users WHERE email = ?",
            email
        )

        if len(rows) != 1:
            flash("Email not found.", "danger")
            return redirect("/login")

        if not check_password_hash(rows[0]["hash"], password):
            flash("Incorrect password.", "danger")
            return redirect("/login")

        session["user_id"] = rows[0]["id"]

        return redirect("/dashboard")

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        if not name:
            flash("Name is required.", "danger")
            return redirect("/register")

        if not email:
            flash("Email is required.", "danger")
            return redirect("/register")

        if password != confirmation:
            flash("Passwords don't match.", "danger")
            return redirect("/register")

        rows = db.execute(
            "SELECT * FROM users WHERE email = ?",
            email
        )

        if len(rows) > 0:
            flash("Email already exists.", "danger")
            return redirect("/register")

        hash_password = generate_password_hash(password)

        db.execute(
            "INSERT INTO users (name, email, hash) VALUES (?, ?, ?)",
            name,
            email,
            hash_password
        )

        flash("Account created successfully! Please log in.", "success")

        return redirect("/login")

    return render_template("register.html")


@app.route("/dashboard")
@login_required
def dashboard():

    user = db.execute(
        "SELECT name FROM users WHERE id = ?",
        session["user_id"]
    )

    subjects = db.execute(
        "SELECT COUNT(*) AS total FROM subjects WHERE user_id = ?",
        session["user_id"]
    )

    tasks = db.execute(
        """
        SELECT COUNT(*) AS total
        FROM tasks
        WHERE user_id = ?
        AND status = 'Completed'
        """,
        session["user_id"]
    )

    notes = db.execute(
        "SELECT COUNT(*) AS total FROM notes WHERE user_id = ?",
        session["user_id"]
    )

    recent_tasks = db.execute(
        """
        SELECT *
        FROM tasks
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT 5
        """,
        session["user_id"]
    )

    return render_template(
        "dashboard.html",
        user=user[0],
        subjects=subjects[0]["total"],
        tasks=tasks[0]["total"],
        notes=notes[0]["total"],
        recent_tasks=recent_tasks
    )

@app.route("/tasks", methods=["GET", "POST"])
@login_required
def tasks_page():

    if request.method == "POST":

        title = request.form.get("title")
        priority = request.form.get("priority")
        due_date = request.form.get("due_date")

        if not title:
            flash("Task title is required.", "danger")
            return redirect("/tasks")

        if not priority:
            flash("Priority is required.", "danger")
            return redirect("/tasks")

        if not due_date:
            flash("Due date is required.", "danger")
            return redirect("/tasks")

        db.execute(
            """
            INSERT INTO tasks
            (user_id, title, priority, due_date)

            VALUES (?, ?, ?, ?)
            """,
            session["user_id"],
            title,
            priority,
            due_date
        )

        return redirect("/tasks")

    tasks = db.execute(
        """
        SELECT *
        FROM tasks
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        session["user_id"]
    )

    return render_template(
        "tasks.html",
        tasks=tasks
    )

@app.route("/edit_task", methods=["POST"])
@login_required
def edit_task():

    task_id = request.form.get("task_id")
    title = request.form.get("title")
    priority = request.form.get("priority")

    db.execute(
        """
        UPDATE tasks
        SET title = ?,
            priority = ?
        WHERE id = ?
        AND user_id = ?
        """,
        title,
        priority,
        task_id,
        session["user_id"]
    )

    return redirect("/tasks")

@app.route("/delete_task", methods=["POST"])
@login_required
def delete_task():

    task_id = request.form.get("task_id")

    db.execute(
        """
        DELETE FROM tasks
        WHERE id = ?
        AND user_id = ?
        """,
        task_id,
        session["user_id"]
    )

    return redirect("/tasks")

@app.route("/complete_task", methods=["POST"])
@login_required
def complete_task():

    task_id = request.form.get("task_id")

    db.execute(
        """
        UPDATE tasks
        SET status = 'Completed'
        WHERE id = ?
        AND user_id = ?
        """,
        task_id,
        session["user_id"]
    )

    return redirect("/tasks")

@app.route("/notes", methods=["GET", "POST"])
@login_required
def notes_page():

    if request.method == "POST":

        title = request.form.get("title")
        category = request.form.get("category")
        content = request.form.get("content")

        if not title:
            flash("Title is required.", "danger")
            return redirect("/notes")

        db.execute(
            """
            INSERT INTO notes
            (user_id, title, category, content)

            VALUES (?, ?, ?, ?)
            """,
            session["user_id"],
            title,
            category,
            content
        )

        flash("Note added successfully!", "success")
        return redirect("/notes")

    notes = db.execute(
        """
        SELECT *
        FROM notes
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        session["user_id"]
    )

    return render_template(
        "notes.html",
        notes=notes
    )


@app.route("/subjects", methods=["GET", "POST"])
@login_required
def subjects_page():

    if request.method == "POST":

        name = request.form.get("name")
        progress = request.form.get("progress")
        study_hours = request.form.get("study_hours")

        if not name:
            flash("Subject name is required.", "danger")
            return redirect("/subjects")

        db.execute(
            """
            INSERT INTO subjects
            (user_id, name, progress, study_hours)

            VALUES (?, ?, ?, ?)
            """,
            session["user_id"],
            name,
            progress,
            study_hours
        )

        flash("Subject added successfully!", "success")

        return redirect("/subjects")

    subjects = db.execute(
        """
        SELECT *
        FROM subjects
        WHERE user_id = ?
        ORDER BY name
        """,
        session["user_id"]
    )

    return render_template(
        "subjects.html",
        subjects=subjects
    )

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/delete_subject", methods=["POST"])
@login_required
def delete_subject():

    subject_id = request.form.get("subject_id")

    db.execute(
        """
        DELETE FROM subjects
        WHERE id = ?
        AND user_id = ?
        """,
        subject_id,
        session["user_id"]
    )

    flash("Subject deleted successfully!", "success")

    return redirect("/subjects")

@app.route("/delete_note", methods=["POST"])
@login_required
def delete_note():

    note_id = request.form.get("note_id")

    db.execute(
        """
        DELETE FROM notes
        WHERE id = ?
        AND user_id = ?
        """,
        note_id,
        session["user_id"]
    )

    flash("Note deleted successfully!", "success")

    return redirect("/notes")

if __name__ == "__main__":
    app.run(debug=True, port=8080)


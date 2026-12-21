from flask import Flask, render_template, request, redirect, session, flash
import sqlite3

app = Flask(__name__, template_folder="templates", static_folder="static")
app.secret_key = "hostel_complaint_secret_2026"

DATABASE = "hostel.db"


def get_db():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db


def create_tables():

    db = get_db()

    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)

    db.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            date TEXT DEFAULT CURRENT_DATE,
            status TEXT DEFAULT 'Pending'
        )
    """)

    admin = db.execute(
        "SELECT * FROM users WHERE email=?",
        ("admin@hostel.com",)
    ).fetchone()

    if not admin:
        db.execute(
            """
            INSERT INTO users
            (name,email,password,role)
            VALUES (?,?,?,?)
            """,
            (
                "Hostel Admin",
                "admin@hostel.com",
                "admin123",
                "admin"
            )
        )

    db.commit()
    db.close()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        db = get_db()

        try:

            db.execute(
                """
                INSERT INTO users
                (name,email,password,role)
                VALUES (?,?,?,'student')
                """,
                (name, email, password)
            )

            db.commit()
            db.close()

            flash("Account created successfully ♡")

            return redirect("/login")

        except sqlite3.IntegrityError:

            db.close()

            flash("Email already registered!")

            return redirect("/register")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        db = get_db()

        user = db.execute(
            """
            SELECT * FROM users
            WHERE email=? AND password=?
            """,
            (email, password)
        ).fetchone()

        db.close()

        if user:

            session["user_id"] = user["id"]
            session["name"] = user["name"]
            session["role"] = user["role"]

            if user["role"] == "admin":
                return redirect("/admin")

            return redirect("/student")

        flash("Invalid email or password!")

    return render_template("login.html")


@app.route("/student")
def student():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()

    complaints = db.execute(
        """
        SELECT * FROM complaints
        WHERE user_id=?
        ORDER BY id DESC
        """,
        (session["user_id"],)
    ).fetchall()

    db.close()

    return render_template(
        "student.html",
        name=session["name"],
        complaints=complaints
    )


@app.route("/complaint", methods=["GET", "POST"])
def complaint():

    if "user_id" not in session:
        return redirect("/login")

    if request.method == "POST":

        category = request.form["category"]
        description = request.form["description"]

        db = get_db()

        db.execute(
            """
            INSERT INTO complaints
            (user_id,category,description)
            VALUES (?,?,?)
            """,
            (
                session["user_id"],
                category,
                description
            )
        )

        db.commit()
        db.close()

        flash("Complaint submitted successfully ✿")

        return redirect("/student")

    return render_template("complaint.html")


@app.route("/admin")
def admin():

    if session.get("role") != "admin":
        return redirect("/login")

    db = get_db()

    complaints = db.execute(
        """
        SELECT complaints.*, users.name, users.email
        FROM complaints
        JOIN users
        ON complaints.user_id = users.id
        ORDER BY complaints.id DESC
        """
    ).fetchall()

    db.close()

    return render_template(
        "admin.html",
        complaints=complaints
    )


@app.route("/update/<int:id>", methods=["POST"])
def update(id):

    if session.get("role") != "admin":
        return redirect("/login")

    status = request.form["status"]

    db = get_db()

    db.execute(
        """
        UPDATE complaints
        SET status=?
        WHERE id=?
        """,
        (status, id)
    )

    db.commit()
    db.close()

    flash("Complaint status updated ♡")

    return redirect("/admin")


@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


if __name__ == "__main__":

    create_tables()

    app.run(debug=True)
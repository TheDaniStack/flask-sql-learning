import sqlite3
from flask import Flask, render_template, g, request, redirect, url_for

app = Flask(__name__)
app.config["DATABASE"] = "school.db"


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")

    return g.db

def create_table():
    db = get_db()

    db.execute("""
    
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY,
            student_id INTEGER,
            amount INTEGER,
            FOREIGN KEY (student_id) REFERENCES students(id)
        )
    
    """)
    db.commit()

def get_students():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()


@app.teardown_appcontext
def close_db(error=None):
    db = g.pop("db", None)

    if db is not None:
        db.close()


@app.route("/students")
def students():
    student_records = get_students()

    return render_template(
        "students.html",
        students=student_records
    )


@app.route("/add-student", methods=['GET', 'POST'])
def add_student_page():

    if request.method == "POST":
        student_name = request.form.get("name")
        student_age = request.form.get("age")

        if not student_name or not student_name.strip():
            return render_template("add_students.html")

        if not student_age:
            return render_template("add_students.html")

        try:
            student_age_to_number = int(student_age)
        except ValueError:
            return render_template("add_students.html")

        if student_age_to_number <= 0:
            return render_template("add_students.html")

        save_student = get_db()
        cursor = save_student.cursor()

        cursor.execute(
            "INSERT INTO students (name, age) VALUES (?, ?)",
            (student_name.strip(), student_age_to_number)
        )

        save_student.commit()

        return redirect(url_for("students"))

    return render_template("add_students.html")


@app.route("/update-student/<int:student_id>", methods=['GET', 'POST'])
def update_student(student_id):

    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student is None:
        return "Student not found"

    if request.method == "POST":

        updated_name = request.form.get("name")
        update_age = request.form.get("age")

        if not updated_name or not updated_name.strip():
            return "Name is required"

        if not update_age:
            return "Age is required"

        try:
            update_age = int(update_age)
        except ValueError:
            return "Age must be a valid number"

        if update_age <= 0:
            return "Age must be greater than zero"

        cursor.execute(
            "UPDATE students SET name = ?, age = ? WHERE id = ?",
            (updated_name.strip(), update_age, student_id)
        )

        db.commit()

        return redirect(url_for("students"))

    return render_template(
        "edit_student.html",
        student=student
    )


@app.route("/delete-student/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    db = get_db()

    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    db.commit()

    return redirect(url_for("students"))


@app.route("/setup-database")
def setup_database():
    create_table()
    return "Payment table created"

@app.route("/add-payment")
def add_payment():
    db = get_db()

    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO payments (student_id, amount) VALUES(?, ?)",
        (2, 5000)
    )
    db.commit()
    return "Payment Successful"


@app.route("/payments")
def payments():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT payments.id, students.name, payments.amount
        FROM payments
        JOIN students
        ON payments.student_id = students.id;
    """)

    payments = cursor.fetchall()
    
    return render_template(
        "payments.html",
        payments=payments
    )


import sqlite3
from flask import Flask, render_template, g, request, redirect, url_for

app = Flask(__name__)


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect("school.db")
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")

    return g.db

def create_table():
    db = get_db()

    db.execute("""
    
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY,
            student_id INTEGER,
            amount INTEGER,
            FOREIGN KEY (student_id) REFERENCES students(id)
        )
    
    """)
    db.commit()

def get_students():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()


@app.teardown_appcontext
def close_db(error=None):
    db = g.pop("db", None)

    if db is not None:
        db.close()


@app.route("/students")
def students():
    student_records = get_students()

    return render_template(
        "students.html",
        students=student_records
    )


@app.route("/add-student", methods=['GET', 'POST'])
def add_student_page():

    if request.method == "POST":
        student_name = request.form.get("name")
        student_age = request.form.get("age")

        if not student_name or not student_name.strip():
            return render_template("add_students.html")

        if not student_age:
            return render_template("add_students.html")

        try:
            student_age_to_number = int(student_age)
        except ValueError:
            return render_template("add_students.html")

        if student_age_to_number <= 0:
            return render_template("add_students.html")

        save_student = get_db()
        cursor = save_student.cursor()

        cursor.execute(
            "INSERT INTO students (name, age) VALUES (?, ?)",
            (student_name.strip(), student_age_to_number)
        )

        save_student.commit()

        return redirect(url_for("students"))

    return render_template("add_students.html")


@app.route("/update-student/<int:student_id>", methods=['GET', 'POST'])
def update_student(student_id):

    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student is None:
        return "Student not found"

    if request.method == "POST":

        updated_name = request.form.get("name")
        update_age = request.form.get("age")

        if not updated_name or not updated_name.strip():
            return "Name is required"

        if not update_age:
            return "Age is required"

        try:
            update_age = int(update_age)
        except ValueError:
            return "Age must be a valid number"

        if update_age <= 0:
            return "Age must be greater than zero"

        cursor.execute(
            "UPDATE students SET name = ?, age = ? WHERE id = ?",
            (updated_name.strip(), update_age, student_id)
        )

        db.commit()

        return redirect(url_for("students"))

    return render_template(
        "edit_student.html",
        student=student
    )


@app.route("/delete-student/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    db = get_db()

    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    db.commit()

    return redirect(url_for("students"))


@app.route("/setup-database")
def setup_database():
    create_table()
    return "Payment table created"

@app.route("/add-payment")
def add_payment():
    db = get_db()

    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO payments (student_id, amount) VALUES(?, ?)",
        (2, 5000)
    )
    db.commit()
    return "Payment Successful"


@app.route("/payments")
def payments():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT payments.id, students.name, payments.amount
        FROM payments
        JOIN students
        ON payments.student_id = students.id;
    """)

    payments = cursor.fetchall()
    
    return render_template(
        "payments.html",
        payments=payments
    )


@app.route("/student-payments")
def student_payments():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT students.name, payments.amount
        FROM stidents, payments
        LEFT JOIN students
        ON students.id = payments.student.id
    """)

    student_payments = cursor.fetchall()

    return render_template(
        "student_payments.html",
        student_payments=student_payments
    )

@app.route("/setup-profiles")
def setup_profiles():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student_profiles (
            student_id INTEGER PRIMARY KEY,
            address TEXT,
            FOREIGN KEY (student_id) REFERENCES students(id)
        )
    """)

    db.commit()

    return "Student profiles table created successfully"

@app.route("/add-profile")
def add_profile():
    db = get_db()
    cursor = db.cursor()
    student_id = 1
    address = "Asaba"
    cursor.execute(
        "INSERT INTO student_profiles (student_id, address) VALUES (?, ?)",
        (student_id, address)
    )
    db.commit()
    return "Added successful!"


@app.route("/profiles")
def profiles():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM student_profiles")

    results = cursor.fetchall()

    return render_template(
        "profiles.html",
        results=results
    )


@app.route("/setup-courses")
def setup_courses():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY,
            course_name TEXT
        )
    """)
    db.commit()

    return "Course Table Created Successful!"

@app.route("/setup-enrollments")
def setup_enrollments():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS enrollments (
            student_id INTEGER,
            course_id INTEGER,
            PRIMARY KEY(student_id, course_id),
            FOREIGN KEY (student_id) REFERENCES students(id),
            FOREIGN KEY (course_id) REFERENCES courses(id)
        )
    """)
    db.commit()
    return "Enrollments table created successful"

@app.route("/enroll-student")
def enroll_student():
    db = get_db()
    cursor = db.cursor()

    student_id = 1
    course_id = 1

    cursor.execute(
        "INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)",
        (student_id, course_id)
    )
    db.commit()
    return "Student enrolled successful"

@app.route("/check-courses")
def check_courses():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM courses")
    results = cursor.fetchall()

    return str([dict(row) for row in results])

@app.route("/add-course")
def add_course():
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO courses (course_name) VALUES (?)",
        ("Python",)
    )
    db.commit()
    return "Added successful!"

@app.route("/enrollments")
def enrollments():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT students.name, courses.course_name
        FROM enrollments
        JOIN students
        ON enrollments.student_id = students.id
        JOIN courses
        ON enrollments.course_id = courses.id
    """)
    
    results = cursor.fetchall()
    
    return render_template(
        "enrollments.html",
        results=results
    )


@app.route("/delete-enrollment", methods=["POST"])
def delete_enrollment():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        DELETE FROM enrollments WHERE student_id = 1 AND course_id = 1
    """)

    db.commit()
    return "Deleted Successful!"


@app.route("/unsafe-search")
def unsafe_search():
    student_name = request.args.get("name", "")

    db = get_db()
    cursor = db.cursor()

    # INTENTIONALLY VULNERABLE: LAB ONLY
    query = "SELECT * FROM students WHERE name = '" + student_name + "'"

    cursor.execute(query)
    results = cursor.fetchall()

    return render_template(
        "unsafe_search.html",
        results=results
    )

@app.route("/create-test-student")
def create_test_student():
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO students (name, age) VALUES (?, ?)",
        ("Test Student", 18)
    )

    db.commit()
    return "Test student created successfully!"


@app.route("/unsafe-update")
def unsafe_update():
    student_id = request.args.get("id", "")
    new_age = request.args.get("age", "")

    db = get_db()
    cursor = db.cursor()

    # INTENTIONALLY VULNERABLE: LOCAL LAB ONLY
    query = (
        "UPDATE students SET age = " + new_age +
        " WHERE id = " + student_id
    )
    
    print("Student ID:", student_id)
    print("New age:", new_age)
    print("Generated SQL:", query)
    
    cursor.execute(query)
    db.commit()

    return "Student record updated!"

@app.route("/test-db-error")
def test_db_error():
    db = get_db()
    cursor = db.cursor()

    try:
        cursor.execute("SELECT * FROM unknown_table")
        results = cursor.fetchall()

    except sqlite3.Error as e:
        return f"Database error: {e}"

    finally:
        print("Database operation finished.")

    return "Query successful!"


@app.route("/test-rollback")
def test_rollback():
    db = get_db()
    cursor = db.cursor()

    try:
        cursor.execute(
            "UPDATE students SET age = ? WHERE id = ?",
            (99, 4)
        )

        # Deliberately cause an error
        cursor.execute("SELECT * FROM unknown_table")

        db.commit()

    except sqlite3.Error as e:
        db.rollback()
        return f"Transaction failed: {e}"

    return "Transaction completed!"

if __name__ == "__main__":
    app.run(debug=True)
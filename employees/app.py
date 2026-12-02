
import mysql.connector
from flask import Flask, request, render_template

app = Flask(__name__)


# MySQL Database Connection
def get_connection():
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="employee_db"
    )
    return con



# Registration Page
@app.route("/register")
def register():
    return render_template("register.html")


# Registration Data Insertion
@app.route("/register", methods=["POST"])
def register_data():

    fullname = request.form.get("fullname")
    username = request.form.get("username")
    email = request.form.get("email")
    password = request.form.get("password")

    # Step 1: Connect to MySQL
    con = get_connection()

    # Step 2: Create Cursor
    cursor = con.cursor()

    # Step 3: Execute Insert Query
    query = """
        INSERT INTO register1
        (fullname, username, email, password)
        VALUES (%s, %s, %s, %s)
    """

    values = (fullname, username, email, password)

    cursor.execute(query, values)

    # Step 4: Commit Data
    con.commit()

    print("Employee Registered Successfully!")

    # Step 5: Close Connection
    cursor.close()
    con.close()

    return "Employee Registered Successfully!"


# Login Page
@app.route("/")
def login_page():
    return render_template("login.html")


# Login Validation
@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username")
    password = request.form.get("password")

    # Step 1: Connect to MySQL
    con = get_connection()

    # Step 2: Create Cursor
    cursor = con.cursor()

    # Step 3: Check Username
    cursor.execute(
        "SELECT username, password FROM register1 WHERE username = %s",
        (username,)
    )

    user = cursor.fetchone()

    # Step 4: Validate Login
    cursor.close()
    con.close()

    if user and user[1] == password:
        return render_template("home.html")
    else:
        return "Invalid username or password!"


if __name__ == "__main__":
    app.run(debug=True)

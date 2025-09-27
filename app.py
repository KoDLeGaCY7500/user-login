from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "my_secret_123"  # Needed for session handling


# -------------------------
# Database Setup
# -------------------------
def init_db():
    if not os.path.exists("users.db"):
        conn = sqlite3.connect("users.db")
        c = conn.cursor()
        c.execute('''CREATE TABLE users (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        username TEXT UNIQUE,
                        password TEXT
                    )''')
        conn.commit()
        conn.close()


# -------------------------
# Routes
# -------------------------
@app.route("/")
def home():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = c.fetchone()
    conn.close()

    if user:
        session["user"] = username
        return redirect(url_for("welcome"))
    else:
        flash("Sorry! This credentials are invalid. Please try again.(Error code: 42069)")
        return redirect(url_for("home"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        try:
            conn = sqlite3.connect("users.db")
            c = conn.cursor()
            c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            conn.close()
            flash("Welcome to our web! Please login.")
            return redirect(url_for("home"))
        except:
            flash("Sorry this username already exists! Please try another one.(Error code:69420)")
            return redirect(url_for("register"))

    return render_template("register.html")


@app.route("/welcome")
def welcome():
    if "user" in session:
        return render_template("welcome.html", username=session["user"])
    else:
        return redirect(url_for("home"))


@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("Goodbye! You have been logged out. Hope we will meet you next time")
    return redirect(url_for("home"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)

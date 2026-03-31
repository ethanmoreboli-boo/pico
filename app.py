from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/signup.html", methods=["GET", "POST"])
def signup():
    connect = sqlite3.connect("database.db")
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        conpassword = request.form["conpassword"]
        with connect as ethan:
            cursor = ethan.cursor()
            cursor.execute("INSERT INTO data \
                           (username, password, conpassword) \
                            VALUES(?,?,?)", (username, password, conpassword))

            ethan.commit()
            return render_template("about.html")
    return render_template("signup.html")

@app.route("/login.html", methods=["GET", "POST"])
def login():
    connect = sqlite3.connect("database.db")
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        with connect as ethan:
            cursor = ethan.cursor()
            cursor.execute("SELECT * FROM data WHERE username=? AND password=?", (username, password))

            user = cursor.fetchmany()

            if user:
                message = "successfully logged in"
                return render_template("about.html", message=message)

            else:
                message = "Incorrect info, Try Again"
                return render_template("login.html", message=message)
            
    return render_template("login.html")
    

@app.route("/about.html")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)


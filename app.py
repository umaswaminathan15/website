from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask("portfolio")

def init_db():
    con = sqlite3.connect('database.db')
    cur = con.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            description TEXT
        )
    ''')
    cur.execute('''
        CREATE TABLE IF NOT EXISTS contact (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            message TEXT
        )
    ''')
    con.commit()
    con.close()


@app.route("/")
def homePage():
    con = sqlite3.connect('database.db')
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("SELECT * FROM projects")
    projects = cur.fetchall()
    con.close()
    return render_template("index.html", projects=projects)

@app.route("/about")
def aboutPage():
    return render_template("about.html")

@app.route("/project", methods=["GET", "POST"])
def projectPage():
    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        con = sqlite3.connect('database.db')
        cur = con.cursor()
        cur.execute("INSERT INTO projects(title, description) VALUES (?, ?)", (title, description))
        con.commit()
        con.close()
        return redirect("/")
    return render_template("projects.html")

@app.route("/contact", methods=["GET", "POST"])
def contactPage():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]
        con = sqlite3.connect('database.db')
        cur = con.cursor()
        cur.execute("INSERT INTO contact(name, email, message) VALUES (?, ?, ?)", (name, email, message))
        con.commit()
        con.close()
        return redirect("/")
    return render_template("contact.html")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
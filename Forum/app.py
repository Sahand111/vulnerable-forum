import sys
import pysqlite3
sys.modules['sqlite3'] = pysqlite3  


import sqlite3  

from flask import Flask, render_template, request, redirect, session
from models import User, Post


SECURE_MODE = True





app = Flask(__name__)
app.secret_key = "dev-secret"

@app.after_request

# SECURE _ MODE
def add_security_headers(response):
    if SECURE_MODE:
        response.headers['Content-Security-Policy'] = "default-src 'self'; script-src 'self'"
    return response












@app.route("/")
def index():
    posts = Post.all()
    return render_template("index.html", posts=posts)


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        User.create(username, password)

        return redirect("/login")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        # SQL Injection vulnerability
        user = User.find(username, password)

        if user:
            session["user"] = username
            return redirect("/")

        return "login failed"

    return render_template("login.html")


@app.route("/post", methods=["GET", "POST"])
def post():

    if "user" not in session:
        return redirect("/login")

    if request.method == "POST":

        title = request.form["title"]
        content = request.form["content"]

        # Stored XSS allowed (content saved directly)
        Post.create(title, content, session["user"])

        return redirect("/")

    return render_template("post.html")


@app.route("/profile/<username>", methods=["GET", "POST"])
def profile(username):

    user = User.get(username)

    if request.method == "POST":

        bio = request.form["bio"]

        User.update_bio(username, bio)

    user = User.get(username)

    return render_template("profile.html", user=user)


@app.route("/search")
def search():

    q = request.args.get("q", "")

    # Reflected XSS vulnerability
    result = f"<h2>You searched for: {q}</h2>"

    return result


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)

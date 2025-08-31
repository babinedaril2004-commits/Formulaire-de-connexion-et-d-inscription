from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Fake "base de données" en mémoire
users = {}

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username] == password:
            return f"<h1>Bienvenue {username} 🎉</h1>"
        else:
            return "<h1>Nom d'utilisateur ou mot de passe incorrect ❌</h1>"

    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        confirm = request.form["confirm"]

        if password != confirm:
            return "<h1>⚠️ Les mots de passe ne correspondent pas</h1>"

        if username in users:
            return "<h1>⚠️ Ce nom d'utilisateur existe déjà</h1>"

        users[username] = password
        return redirect(url_for("login"))

    return render_template("register.html")

if __name__ == "__main__":
    app.run(debug=True)

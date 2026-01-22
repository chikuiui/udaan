from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "udaan-secret-key"

# ---------------- ADMIN CREDENTIALS ----------------
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "udaan123"

# ---------------- IN-MEMORY DATA ----------------
ENQUIRIES = []

# ---------------- PUBLIC ROUTES ----------------
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/locations")
def locations():
    return render_template("locations.html")

@app.route("/resources")
def resources():
    return render_template("resources.html")

# ---------------- CONSULTATION ----------------
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        ENQUIRIES.append({
            "parent": request.form["parent"],
            "child": request.form["child"],
            "message": request.form["message"]
        })
        return redirect(url_for("home"))

    return render_template("contact.html")

# ---------------- ADMIN ----------------
@app.route("/admin")
def admin():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    return render_template("admin.html", enquiries=ENQUIRIES)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if (
            request.form.get("username") == ADMIN_USERNAME
            and request.form.get("password") == ADMIN_PASSWORD
        ):
            session["logged_in"] = True
            return redirect(url_for("admin"))

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)

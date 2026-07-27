from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from resume_analyzer import analyze_resume
import os

app = Flask(__name__)
app.secret_key = "jobconnect_secret_key"

# ---------------- Database Configuration ----------------

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf", "doc", "docx"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

db = SQLAlchemy(app)

# ---------------- Database Model ----------------

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fullname = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)

class ResumeHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    filename = db.Column(db.String(255), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    skills = db.Column(db.Text)
    jobs = db.Column(db.Text)
    

# ---------------- Create Database ----------------

with app.app_context():
    db.create_all()

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

# ---------------- Helper Function ----------------

def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )

# ---------------- Home ----------------

@app.route("/")
def home():
    return render_template("index.html")

# ---------------- Register ----------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return "Email already registered!"
        hashed_password = generate_password_hash(password)

        user = User(
            fullname=fullname,
            email=email,
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")

# ---------------- Login ----------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            session["user_id"] = user.id
            session["fullname"] = user.fullname
            session["email"] = user.email

            return redirect(url_for("dashboard"))

        return "Invalid Email or Password"

    return render_template("login.html")

# ---------------- Dashboard ----------------

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    history = ResumeHistory.query.filter_by(user_id=session["user_id"]).all()

    total_resumes = len(history)

    if total_resumes > 0:
        highest_score = max(r.score for r in history)
        average_score = round(sum(r.score for r in history) / total_resumes)
    else:
        highest_score = 0
        average_score = 0

    return render_template(
        "dashboard.html",
        fullname=session["fullname"],
        email=session["email"],
        total_resumes=total_resumes,
        highest_score=highest_score,
        average_score=average_score
    )

# ---------------- Profile ----------------

@app.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect(url_for("login"))

    user = db.session.get(User, session["user_id"])

    return render_template("profile.html", user=user)

# ---------------- Jobs ----------------

@app.route("/jobs")
def jobs():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("jobs.html")

# ---------------- Resume Upload ----------------

@app.route("/resume", methods=["GET", "POST"])
def resume():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        if "resume" not in request.files:
            return "No file selected."

        file = request.files["resume"]

        if file.filename == "":
            return "Please choose a file."

        if file and allowed_file(file.filename):

            filename = secure_filename(file.filename)

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                filename
            )

            file.save(filepath)

            analysis = analyze_resume(filepath)

            history = ResumeHistory(
                user_id=session["user_id"],
                filename=filename,
                score=analysis["score"],
                skills=", ".join(analysis["skills"]),
                jobs=", ".join(analysis["jobs"])
            )

            db.session.add(history)
            db.session.commit()

            return render_template(
                "result.html",
                score=analysis["score"],
                skills=analysis["skills"],
                missing_skills=analysis["missing_skills"],
                jobs=analysis["jobs"],
                suggestions=analysis["suggestions"]
            )

        return "Only PDF, DOC and DOCX files are allowed."

    return render_template("resume.html")

# ---------------- Resume History ----------------

@app.route("/history")
def history():

    if "user_id" not in session:
        return redirect(url_for("login"))

    records = ResumeHistory.query.filter_by(
        user_id=session["user_id"]
    ).order_by(
        ResumeHistory.id.desc()
    ).all()

    return render_template(
        "history.html",
        records=records
    )

# ---------------- Delete Resume History ----------------

@app.route("/delete_history/<int:record_id>")
def delete_history(record_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    record = ResumeHistory.query.filter_by(
        id=record_id,
        user_id=session["user_id"]
    ).first()

    if record:
        db.session.delete(record)
        db.session.commit()

    return redirect(url_for("history"))

# ---------------- Logout ----------------

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))

# ---------------- Run ----------------

if __name__ == "__main__":
    app.run(debug=True)
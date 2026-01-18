from flask import Flask, render_template, request, redirect, session, jsonify
import sqlite3, json
from backend import preprocessing, recommendation

app = Flask(__name__)
app.secret_key = "career-guidance-secret"

DB_PATH = "backend/database/students.db"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def login():
    session["user"] = request.form["email"]
    return redirect("/demographics")


@app.route("/register", methods=["POST"])
def register():
    session["user"] = request.form["email"]
    return redirect("/demographics")


@app.route("/demographics", methods=["GET", "POST"])
def demographics():
    if request.method == "POST":
        data = dict(request.form)
        conn = sqlite3.connect(DB_PATH)
        conn.execute("""
        INSERT INTO students 
        (name, age, stream, subject1, subject2, subject3, interests)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            data["name"], data["age"], data["stream"],
            data["subject1"], data["subject2"], data["subject3"],
            data["interests"]
        ))
        conn.commit()
        conn.close()
        return redirect("/psychometric")
    return render_template("demographics.html")


@app.route("/get_psychometric_questions")
def get_psychometric_questions():
    return jsonify([
        {"questionText": "I enjoy solving problems", "options": ["Yes", "No"]},
        {"questionText": "I like working with people", "options": ["Yes", "No"]}
    ])


@app.route("/psychometric", methods=["GET", "POST"])
def psychometric():
    if request.method == "POST":
        session["psychometric"] = json.loads(request.form["responses"])
        return redirect("/assessment")
    return render_template("psychometric.html")


@app.route("/get_activity_questions")
def get_activity_questions():
    return jsonify([
        {"sectionName": "Creativity", "questionText": "Describe a project you enjoyed"},
        {"sectionName": "Logic", "questionText": "Explain how you solve a problem"}
    ])


@app.route("/assessment", methods=["GET", "POST"])
def assessment():
    if request.method == "POST":
        session["activity"] = json.loads(request.form["responses"])
        return redirect("/dashboard")
    return render_template("assessment.html")


@app.route("/dashboard")
def dashboard():
    result = recommendation.generate_recommendation(
        session.get("psychometric"),
        session.get("activity")
    )
    return render_template("dashboard.html", careers=result)


if __name__ == "__main__":
    app.run(debug=True)

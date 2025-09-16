import os
import pandas as pd
from flask import Flask, render_template, request, redirect, send_file
from timetable_generator import generate_timetable

app = Flask(__name__)
UPLOAD_FOLDER = "data"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return redirect("/dashboard")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/upload", methods=["POST"])
def upload():
    for key in ["courses", "faculty", "rooms", "students"]:
        file = request.files.get(key)
        if file:
            filepath = os.path.join(UPLOAD_FOLDER, f"{key}.csv")
            file.save(filepath)
    return redirect("/dashboard")

@app.route("/generate")
def generate():
    try:
        timetable = generate_timetable(
            os.path.join(UPLOAD_FOLDER, "courses.csv"),
            os.path.join(UPLOAD_FOLDER, "faculty.csv"),
            os.path.join(UPLOAD_FOLDER, "rooms.csv"),
            os.path.join(UPLOAD_FOLDER, "students.csv"),
        )
        output_path = os.path.join(UPLOAD_FOLDER, "timetable.xlsx")
        timetable.to_excel(output_path, index=False)
        return send_file(output_path, as_attachment=True)
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Be Nguyen", "course": "SWE40006"},
    {"id": 2, "name": "Alex Tran", "course": "COS30045"}
]

@app.route("/")
def home():
    return "Student Management Web App - Docker Deployment"

@app.route("/students")
def get_students():
    return jsonify(students)

@app.route("/student/<int:id>")
def get_student(id):
    for student in students:
        if student["id"] == id:
            return jsonify(student)
    return {"error": "Student not found"}, 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
from flask import Flask, request, jsonify

app = Flask(__name__)

students = []
student_id = 1

@app.route('/')
def home():
    return "Student API Running"

@app.route('/add', methods=['POST'])
def add_student():
    global student_id
    data = request.json
    data["id"] = student_id   # 👈 ADD THIS LINE
    students.append(data)
    student_id += 1
    return {"message": "Student added"}

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)
@app.route('/delete/<int:id>', methods=['DELETE'])
def delete_student(id):
    global students
    students = [s for s in students if s["id"] != id]
    return {"message": "Student deleted"}


if __name__ == '__main__':
    app.run(debug=True)
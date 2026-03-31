
import json

students = []
def create_student(student,student_id, name_student, age, state, course_program):
    
    student = {
        "student_id": student_id,
        "name_student": name_student,
        "Age": age,
        "course_program": course_program,
        "state": state
    }
    students.append(student)
    print(f"student{name_student} successfully created")
    
def json_student(students):
    with open("students.json", "w") as archive:
        json.dump(student, archive)
    
    
    for student in students:
        print(f"student_id: {student ['student_id']}")
        print(f"name_student: {student ['name_student']}")
        print(f"Age: {student ['Age']}")
        print(f"course_program: {student['course_program']}")
        print(f"State: {student ['State']}")
        
    
def list_student(students):
    if not students:
        print("There are no students registered yet")
        return
    print("students list:")
    for students in students:
        print(f"estudent_id: {student['ID']} | name_student: {student['name_student']} | age: {student['age']} | course_program: {student['course_program']} | state: {student['state']}")
        

def search_student(students, student_id):
    for student in students:
        if student['ID'] == student_id:
            print(f"estudiante encontrado:")
            print(f"estudent_id: {student['ID']} | name_student: {student['name_student']} | age: {student['age']} | course_program: {student['course_program']} | state: {student['state']}")
            return
        
def update_student(students, student_id):
    for student in students:
        if student['ID'] == student_id:
            new_name= input("Enter new student name: ")
            new_age = int(input("Enter new student age: "))
            student['name_student'] = new_name
            student['age'] = new_age
            print("student successfully updated.")
            return
    print("student not found.")


def delete_student(student, student_id):
    for student in students:
        if student ['ID'] == student_id:
            students.remove(student)
            print("student successfully eliminated.")
            return
    print("student not found.")
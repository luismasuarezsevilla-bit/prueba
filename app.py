from diccionario import *
from archivo import save_student, load_student

def app():
    students= load_student
    students.clear()
    students.extend(students)
# The `while True` loop causes the menu to display continuously until the user chooses to exit.

while True:
        print("student registration menu")
        
        
        print("1", "Register student")
        print("2", "List of students")
        print("3", "Search student")
        print("4", "Update student")
        print("5", "Delete student")
        print("6", "Exit")
    
    
        opcion = input("Which option would you like to choose today?: ")
    

    
        if opcion == "1":
            while True:
                try:
                    student_id = int(input(" Add student ID: "))
                    break
                except ValueError:
                    print("Error, please enter the ID again.")
            
            while True:
                
                    name_student = input(" Add student name: ")
                    if name_student.replace(" ","").isalpha():
                        break
                    else:
                        print("Error: Enter name correctly.")
               
            Age = int(input("Add student age: "))
            
            course_program = input("add (course or program) of the student: ")
            
            State = input(" Enter the status (Active or Inactive) of the student: ")
            print(f"State: {State}")

            save_student(students)
            load_student(students,student_id,name_student,age,course_program,state)
            
        elif opcion == "2":
            
            list_student(students)
            
        elif opcion == "3":
            
            student_id = int(input("Search student by ID: "))
            search_student(students, student_id)
        
        elif opcion == "4":
            student_id = int(input("Enter the ID of the student who will be updating: "))
            update_student(student_id, students)
            save_student(student_id)
            print("Saved student changes.")
        
        elif opcion == "5":
            
            students_id = int(input(" Enter the ID of the student you are going to delete: "))
            delete_student(students, student_id)
            save_student(students_id)
            
        elif opcion == "6":
            print("Have a good day. See you soon!")
            break
        
        else:
            print("Invalid option: please choose an option from 1 to 6, thank you.")
            

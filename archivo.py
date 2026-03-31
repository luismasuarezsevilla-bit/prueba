import json 

def save_student(students):
    with open ("student.json", "w") as file:
        json.dump(students, file)
    print("Estudiante guardado exitosamente.")
    
def load_student():
    students = [] 
    try:
        with open("student.json", "r") as archive:
            students = json.load(archive)
            print("Estudiante cargado desde el archivo estudiante.json")
    except FileNotFoundError:
        print("No se encontro el archivo estudiante.json")
    return students
students = []

def add_student():
    roll = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")
    marks = int(input("Enter Marks: "))

    student = {
        "roll": roll,
        "name": name,
        "marks": marks
    }

    students.append(student)
    print("Student Added Successfully!")

def view_students():
    if len(students) == 0:
        print("No Student Records Found!")
        return

    print("\nStudent Records:")
    print("Roll\tName\tMarks")

    for student in students:
        print(student["roll"], "\t", student["name"], "\t", student["marks"])

def search_student():
    roll = int(input("Enter Roll Number to Search: "))

    for student in students:
        if student["roll"] == roll:
            print("Student Found!")
            print(student)
            return

    print("Student Not Found!")

def update_student():
    roll = int(input("Enter Roll Number to Update: "))

    for student in students:
        if student["roll"] == roll:
            student["name"] = input("Enter New Name: ")
            student["marks"] = int(input("Enter New Marks: "))
            print("Record Updated Successfully!")
            return

    print("Student Not Found!")

def delete_student():
    roll = int(input("Enter Roll Number to Delete: "))

    for student in students:
        if student["roll"] == roll:
            students.remove(student)
            print("Student Deleted Successfully!")
            return

    print("Student Not Found!")

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        view_students()

    elif choice == 3:
        search_student()

    elif choice == 4:
        update_student()

    elif choice == 5:
        delete_student()

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
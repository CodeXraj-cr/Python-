
students = []


# Add Student
def add_student():
    roll = int(input("Enter Roll Number: "))

    # Check duplicate roll number
    for student in students:
        if student["roll"] == roll:
            print("Student already exists!")
            return

    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    marks = float(input("Enter Marks: "))

    student = {
        "roll": roll,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!")


# View All Students
def view_students():
    if len(students) == 0:
        print("No student records found!")
        return

    print("\n--- Student Records ---")

    for student in students:
        print("-----------------------")
        print("Roll Number:", student["roll"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Marks:", student["marks"])


# Search Student
def search_student():
    roll = int(input("Enter Roll Number to Search: "))

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            print("Marks:", student["marks"])
            return

    print("Student not found!")


# Update Student
def update_student():
    roll = int(input("Enter Roll Number to Update: "))

    for student in students:
        if student["roll"] == roll:
            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Course")
            print("4. Update Marks")

            choice = input("Enter your choice: ")

            if choice == "1":
                student["name"] = input("Enter New Name: ")

            elif choice == "2":
                student["age"] = int(input("Enter New Age: "))

            elif choice == "3":
                student["course"] = input("Enter New Course: ")

            elif choice == "4":
                student["marks"] = float(input("Enter New Marks: "))

            else:
                print("Invalid choice!")
                return

            print("Student updated successfully!")
            return

    print("Student not found!")


# Delete Student
def delete_student():
    roll = int(input("Enter Roll Number to Delete: "))

    for student in students:
        if student["roll"] == roll:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")


# Main Menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")

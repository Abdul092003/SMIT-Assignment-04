# Student Records Management System (SRMS) using List of Dictionaries
# -------------------------------------------------------------------
# Features:
# 1. Add Student
# 2. Display Students
# 3. Search Student
# 4. Update Record
# 5. Delete Record
# 6. Sort Records by Marks (Descending)
# 7. Exit

# For storing student records
students_records = []

# 1. Add Student
def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter student roll number: ")
    course = input("Enter student course: ")
    try:
        marks = int(input("Enter student marks: "))
    except ValueError:
        print("Invalid input for marks. Please enter a number.")
        return
    student = {"name": name, "roll_no": roll_no, "course": course, "marks": marks}
    students_records.append(student)
    print("Student added successfully!\n")

# 2. Display Students
def display_records():
    if students_records:
        print("\n----------- Student Records -----------")
        for student in students_records:
            print(f"Name   : {student['name']}")
            print(f"Roll No: {student['roll_no']}")
            print(f"Course : {student['course']}")
            print(f"Marks  : {student['marks']}")
            print("---------------------------------------")
    else:
        print("No records found. Please add students first.\n")

# 3. Search Student
def search_student():
    if students_records:
        roll_no = input("Enter roll number to search: ")
        for index, student in enumerate(students_records):
            if roll_no == student["roll_no"]:
                return student, index
        return None, None
    else:
        print("No records available. Please add students first.\n")
        return None, None

# 4. Update Marks
def update_marks():
    student_found, index = search_student()
    if student_found:
        print("\nRecord Found:")
        print(f"Name   : {student_found['name']}")
        print(f"Roll No: {student_found['roll_no']}")
        print(f"Course : {student_found['course']}")
        print(f"Marks  : {student_found['marks']}")
        try:
            new_marks = int(input("Enter new marks: "))
            students_records[index]["marks"] = new_marks
            print("Record updated successfully!\n")
        except ValueError:
            print("Invalid input for marks. Update failed.\n")
    else:
        print("Student not found. Update failed.\n")

# 5. Delete Record
def delete_record():
    student_found, _ = search_student()
    if student_found:
        students_records.remove(student_found)
        print("Record deleted successfully!\n")
    else:
        print("Student not found. Deletion failed.\n")

# 6. Sort Records by Marks (Descending)
def sort_records():
    if students_records:
        students_records.sort(key=lambda x: x["marks"], reverse=True)
        print("Records sorted by marks (highest first).\n")
    else:
        print("No records to sort.\n")

# -------- Main Menu Loop --------
while True:
    print("\n========= Student Records Management System =========")
    print("1. Add Student Record")
    print("2. Display Student Records")
    print("3. Search Student Record")
    print("4. Update Student Record")
    print("5. Delete Student Record")
    print("6. Sort Records by Marks")
    print("7. Exit")
    print("=====================================================")

    option = input("Enter your choice (1-7): ")

    if option == '1':
        add_student()
    elif option == '2':
        display_records()
    elif option == '3':
        student, _ = search_student()
        if student:
            print("\nStudent Found:")
            print(f"Name   : {student['name']}")
            print(f"Roll No: {student['roll_no']}")
            print(f"Course : {student['course']}")
            print(f"Marks  : {student['marks']}\n")
        else:
            print("Student not found.\n")
    elif option == '4':
        update_marks()
    elif option == '5':
        delete_record()
    elif option == '6':
        sort_records()
    elif option == '7':
        print("Exiting Student Records Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 7.\n")

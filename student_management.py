import csv
import os

filename = "students.csv"

def load_students():
    students = []

    if os.path.exists(filename):
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)
            students = list(reader)

    return students


def save_students(students):
    with open(filename, "w", newline="") as file:
        fieldnames = ["Roll Number", "Name", "Marks"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(students)


def add_student():
    students = load_students()

    roll = input("Enter Roll Number: ")

    for student in students:
        if student["Roll Number"] == roll:
            print("Student already exists!")
            return

    name = input("Enter Student Name: ")
    marks = input("Enter Marks: ")

    students.append({
        "Roll Number": roll,
        "Name": name,
        "Marks": marks
    })

    save_students(students)
    print("Student added successfully!")


def search_student():
    students = load_students()

    roll = input("Enter Roll Number to search: ")

    for student in students:
        if student["Roll Number"] == roll:
            print("\nStudent Details")
            print("Roll Number:", student["Roll Number"])
            print("Name:", student["Name"])
            print("Marks:", student["Marks"])
            return

    print("Student not found!")


def delete_student():
    students = load_students()

    roll = input("Enter Roll Number to delete: ")

    for student in students:
        if student["Roll Number"] == roll:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully!")
            return

    print("Student not found!")


def display_students():
    students = load_students()

    if not students:
        print("No student records found!")
        return

    print("\n--- STUDENT DETAILS ---")

    for student in students:
        print("Roll Number:", student["Roll Number"])
        print("Name:", student["Name"])
        print("Marks:", student["Marks"])
        print("----------------------")


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Delete Student")
    print("4. Display Students")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()

    elif choice == '2':
        search_student()

    elif choice == '3':
        delete_student()

    elif choice == '4':
        display_students()

    elif choice == '5':
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")
import json
import os
from datetime import date

DATA_FOLDER = os.path.join(os.path.dirname(__file__), "data")

os.makedirs(DATA_FOLDER, exist_ok=True)


def load_data(filename):
    path = os.path.join(DATA_FOLDER, filename)

    if not os.path.exists(path):
        with open(path, "w") as file:
            json.dump([], file)

    try:
        with open(path, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_data(filename, data):
    path = os.path.join(DATA_FOLDER, filename)

    with open(path, "w") as file:
        json.dump(data, file, indent=4)


def add_student():
    students = load_data("students.json")

    student_id = input("Enter Student ID: ")

    for student in students:
        if student["student_id"] == student_id:
            print("Student ID already exists.")
            return

    student = {
        "student_id": student_id,
        "name": input("Enter Name: "),
        "age": input("Enter Age: "),
        "course": input("Enter Course: "),
        "email": input("Enter Email: "),
        "phone": input("Enter Phone Number: "),
    }

    students.append(student)
    save_data("students.json", students)
    print("Student registered successfully.")


def view_students():
    students = load_data("students.json")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nStudent ID:", student["student_id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Email:", student["email"])
        print("Phone:", student["phone"])


def search_student():
    students = load_data("students.json")
    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["student_id"] == student_id:
            print("\nStudent Found")
            for key, value in student.items():
                print(key.replace("_", " ").title() + ":", value)
            return

    print("Student not found.")


def update_student():
    students = load_data("students.json")
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["student_id"] == student_id:
            print("Press Enter to keep the existing value.")

            name = input("New Name: ")
            age = input("New Age: ")
            course = input("New Course: ")
            email = input("New Email: ")
            phone = input("New Phone: ")

            if name:
                student["name"] = name
            if age:
                student["age"] = age
            if course:
                student["course"] = course
            if email:
                student["email"] = email
            if phone:
                student["phone"] = phone

            save_data("students.json", students)
            print("Student updated successfully.")
            return

    print("Student not found.")


def delete_student():
    students = load_data("students.json")
    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["student_id"] == student_id:
            students.remove(student)
            save_data("students.json", students)
            print("Student deleted successfully.")
            return

    print("Student not found.")


def register_internship():
    students = load_data("students.json")
    internships = load_data("internships.json")

    student_id = input("Enter Student ID: ")

    student = None
    for item in students:
        if item["student_id"] == student_id:
            student = item
            break

    if student is None:
        print("Please register the student first.")
        return

    internship = {
        "student_id": student_id,
        "student_name": student["name"],
        "company": input("Enter Company Name: "),
        "program": input("Enter Internship Program: "),
        "start_date": input("Enter Internship Start Date: "),
        "registration_date": str(date.today()),
    }

    internships.append(internship)
    save_data("internships.json", internships)
    print("Internship registration successful.")


def view_internships():
    internships = load_data("internships.json")

    if not internships:
        print("No internship records found.")
        return

    for internship in internships:
        print("\nStudent:", internship["student_name"])
        print("Student ID:", internship["student_id"])
        print("Company:", internship["company"])
        print("Program:", internship["program"])
        print("Start Date:", internship["start_date"])
        print("Registration Date:", internship["registration_date"])


def mark_attendance():
    students = load_data("students.json")
    attendance = load_data("attendance.json")

    student_id = input("Enter Student ID: ")

    student = None
    for item in students:
        if item["student_id"] == student_id:
            student = item
            break

    if student is None:
        print("Student not found.")
        return

    status = input("Enter Attendance (Present/Absent): ").strip().title()

    if status not in ["Present", "Absent"]:
        print("Invalid attendance status.")
        return

    record = {
        "student_id": student_id,
        "student_name": student["name"],
        "date": str(date.today()),
        "status": status,
    }

    attendance.append(record)
    save_data("attendance.json", attendance)
    print("Attendance saved successfully.")


def view_attendance():
    attendance = load_data("attendance.json")

    if not attendance:
        print("No attendance records found.")
        return

    for record in attendance:
        print(
            record["date"],
            "|",
            record["student_id"],
            "|",
            record["student_name"],
            "|",
            record["status"],
        )


def add_performance():
    students = load_data("students.json")
    performance = load_data("performance.json")

    student_id = input("Enter Student ID: ")

    student = None
    for item in students:
        if item["student_id"] == student_id:
            student = item
            break

    if student is None:
        print("Student not found.")
        return

    marks = []

    for i in range(1, 6):
        while True:
            try:
                mark = float(
                    input("Enter marks for Subject " + str(i) + " (out of 100): ")
                )
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    percentage = sum(marks) / 5

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "Fail"

    record = {
        "student_id": student_id,
        "student_name": student["name"],
        "marks": marks,
        "total": sum(marks),
        "percentage": round(percentage, 2),
        "grade": grade,
    }

    performance.append(record)
    save_data("performance.json", performance)

    print("Performance saved successfully.")
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)


def view_performance():
    performance = load_data("performance.json")

    if not performance:
        print("No performance records found.")
        return

    for record in performance:
        print("\nStudent:", record["student_name"])
        print("Student ID:", record["student_id"])
        print("Marks:", record["marks"])
        print("Total:", record["total"], "/ 500")
        print("Percentage:", record["percentage"], "%")
        print("Grade:", record["grade"])


def main():
    load_data("students.json")
    load_data("internships.json")
    load_data("attendance.json")
    load_data("performance.json")

    while True:
        print("\n===== STUDENT & INTERNSHIP MANAGEMENT SYSTEM =====")
        print("1. Register Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Register for Internship")
        print("7. View Internships")
        print("8. Mark Attendance")
        print("9. View Attendance")
        print("10. Add Student Performance")
        print("11. View Student Performance")
        print("12. Exit")

        choice = input("Enter your choice: ")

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
            register_internship()
        elif choice == "7":
            view_internships()
        elif choice == "8":
            mark_attendance()
        elif choice == "9":
            view_attendance()
        elif choice == "10":
            add_performance()
        elif choice == "11":
            view_performance()
        elif choice == "12":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

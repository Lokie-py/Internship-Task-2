class Student:

    def __init__(self, student_id, name, course, marks):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.marks = marks

    def display_details(self):
        
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("Marks:", self.marks)

    def calculate_percentage(self):
        percentage = sum(self.marks) / len(self.marks)
        print("Percentage:", percentage, "%")


student_id = input("Enter Student ID: ")
name = input("Enter Student Name: ")
course = input("Enter Course: ")

marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)

student = Student(student_id, name, course, marks)

student.display_details()
student.calculate_percentage()
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):

    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def display(self):
        super().display()
        print("Course:", self.course)


class Intern(Person):

    def __init__(self, name, age, company):
        super().__init__(name, age)
        self.company = company

    def display(self):
        super().display()
        print("Company:", self.company)


student = Student("Rahul", 21, "Python Programming")
intern = Intern("Amit", 22, "DevTech IT Solution")

print("===== STUDENT DETAILS =====")
student.display()

print("\n===== INTERN DETAILS =====")
intern.display()

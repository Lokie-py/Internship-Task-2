def calculate_percentage(marks):
    total = sum(marks)
    percentage = total / len(marks)
    return percentage


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "Fail"


name = input("Enter student name: ")

marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)

percentage = calculate_percentage(marks)
grade = calculate_grade(percentage)


print("Name:", name)
print("Total Marks:", sum(marks))
print("Percentage:", percentage, "%")
print("Grade:", grade)
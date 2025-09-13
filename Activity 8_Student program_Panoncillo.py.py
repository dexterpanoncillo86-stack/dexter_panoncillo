
students = ["Dexter", "Rechie", "bor"]  

print("Student Names:")
for name in students:
    print("-", name)


course_codes = ("CS101", "MATH201", "ENG150")  

print("\nCourse Codes:")
for code in course_codes:
    print("-", code)

grades = {
    "Dexter": "A",
    "Rechie": "B+",
    "bor": "A-"
}

print("\nStudent Grades:")
for student, grade in grades.items():
    print(f"{student}: {grade}")
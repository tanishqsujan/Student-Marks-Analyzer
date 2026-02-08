students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print(f"Student {i + 1}")
    name = input("Enter student name: ")
    
    m1 = float(input("Enter marks for subject 1: "))
    m2 = float(input("Enter marks for subject 2: "))
    m3 = float(input("Enter marks for subject 3: "))
    
    average = (m1 + m2 + m3) / 3
    
    student = {
        "name": name,
        "marks": [m1, m2, m3],
        "average": average,
        "result": "Pass" if average >= 40 else "Fail"
    }
    
    students.append(student)
    
for student in students:
    print(f"Name: {student['name']}")
    print(f"Average Marks: {student['average']:.2f}")
    print(f"Result: {student['result']}")
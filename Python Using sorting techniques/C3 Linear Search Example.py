# C3 Linear Search Example

students = ["Amit", "Riya", "Karan", "Neha", "Rahul"]

name = input("Enter student name to search: ")

found = False

for student in students:
    if student == name:
        found = True
        break

if found:
    print(name, "is Present.")
else:
    print(name, "is Absent.")
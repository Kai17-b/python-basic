print("--------------- Demo the Loop with Index-----------")

students_tuple = (
    ("John", 20, "Computer Science", 3.8),
    ("Mai", 18, "Marketing", 3.2),
    ("King", 24, "AI and ML", 4.0),
    ("Thua", 21, "VCL", 3.5),
)

for index, student in enumerate(students_tuple):
    name, age, major, gpa = student
    print(f"Student {index + 1}:")
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Major: {major}")
    print(f"GPA: {gpa}")
    print()

for index, student in enumerate(students_tuple):
    name, age, major, gpa = student
    if gpa > 3.5:
        print(f"Student {index + 1} has a GPA greater than 3.5:")
        print(f"Name: {name}")
        print(f"Age: {age}")
        print(f"Major: {major}")
        print(f"GPA: {gpa}")
        print()

fruits_set = {"apple", "banana", "cherry", "date", "elderberry"}
print("--------------- Demo the Loop with Set-----------")
print("Set of fruits: ", fruits_set)
for fruit in fruits_set:
    print(fruit)
    
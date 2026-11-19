# print("------- Dêm Dictionary-------------")
# print("student")
# print("")
# student_class =[
#     {
#         "id": 12345,   
#         "name": "John",
#         "age": 20,
#         "major": "Computer Science",
#         "gpa": 3.8
#     }, 
#     {
#         "id": 31234,   
#         "name": "mai",
#         "age": 18,
#         "major": "marketing",
#         "gpa": 3.2
#     },
#     {
#         "id": 68778,   
#         "name": "king",
#         "age": 24,
#         "major": "AI and ML",
#         "gpa": 4.0
#     },
#     {
#         "id": 32454,   
#         "name": "thua",
#         "age": 21,
#         "major": "VCL",
#         "gpa": 3.5
#     },
# ]

# top_student = None
# max_gpa = -1

# for student in student_class:
#     gpa = student["gpa"]
#     if gpa > max_gpa:
#         max_gpa = gpa
#         top_student = student

# print("Top Student:")
# for key, value in top_student.items():
#     print(f"{key}: {value}")



# print("------- Dem Dictionary -------------")
# print("STUDENT\n")

# new_student_class = [
#     {"id": 12345, "name": "John", "age": 20, "major": "Computer Science", "gpa": 3.8},
#     {"id": 31234, "name": "Mai", "age": 18, "major": "Marketing", "gpa": 3.2},
#     {"id": 68778, "name": "King", "age": 24, "major": "AI and ML", "gpa": 3.7},
#     {"id": 32454, "name": "Thua", "age": 21, "major": "VCL", "gpa": 3.5},
#     {"id": 45678, "name": "Anna", "age": 19, "major": "Data Science", "gpa": 3.9},
#     {"id": 56789, "name": "David", "age": 22, "major": "Software Engineering", "gpa": 3.9},
#     {"id": 67890, "name": "Lisa", "age": 20, "major": "Artificial Intelligence", "gpa": 3.6},
#     {"id": 78901, "name": "Tom", "age": 23, "major": "Information Technology", "gpa": 3.9},
# ]

# for student in new_student_class:
#     print(student)


# max_gpa = -1
# top_students = []
# for student in new_student_class:
#     if student["gpa"] > max_gpa:
#         max_gpa = student["gpa"]
#         top_students = [student]  # Start a new list with the current student
#     elif student["gpa"] == max_gpa:
#         top_students.append(student)  # Add the current student to the list of top students

# for top_student in top_students:
#     print("\nTop Student:")
#     for key, value in top_student.items():
#         print(f"{key}: {value}")

football_players = [
    {"name": "Lionel Messi", "position": "Forward", "team": "Paris Saint-Germain", "goals": 30},
    {"name": "Cristiano Ronaldo", "position": "Forward", "team": "Manchester United", "goals": 25},
    {"name": "Neymar Jr.", "position": "Forward", "team": "Paris Saint-Germain", "goals": 20},
    {"name": "Kevin De Bruyne", "position": "Midfielder", "team": "Manchester City", "goals": 10},
    {"name": "Virgil van Dijk", "position": "Defender", "team": "Liverpool", "goals": 5},
]   

for player in football_players:
    print(player)

max_goals = -1
top_scorers = []

for player in football_players:
    if player["goals"] > max_goals:
        max_goals = player["goals"]
        top_scorers = [player]
    elif player["goals"] == max_goals:
        top_scorers.append(player)

print(f"\nTop Scorers (with {max_goals} goals):")
for scorer in top_scorers:
    print(scorer)
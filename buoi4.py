#------------- BAI 1-------------------------
# def main() -> None:
#     print("------basic for loop patern in python")

#     print("for i in range")
#     for i in range(5):
#         print(i, end=" ")

#     print("\n")

#     print("for in range(start, stop)")
#     for i in range(5, 10):
#         print(i, end=" ")

#     print("\n")
    
#     print("for in range(start, stop, step)")
#     for i in range(10, 25, 2):
#         print(i, end=" ")
#     print("\n")

#     print("for in list")
#     fruits = ["apple", "banana", "orange"]
#     for item in fruits:
#         print(item, end=" ")
#     print("\n")

#     print("for in dictionary")
#     person = {"name": "nguyen van a", "age": 20, "city": "hcmc"}
#     for key in person:
#         print(key, person[key])
#     print("\n")












#--------------------------BAI 2-------------------------
# # if __name__ == "__main__":
# #     main()

# import math 
# def main() -> None:
#     print("---Demo math----")

#     print("-----min, max-----")
#     numberOne = 100
#     numberTwo = 200
    
#     print(f"min: {min(numberOne, numberTwo)}")
#     print(f"max: {max(numberOne, numberTwo)}")

#     print("------- square of root------")
#     numberThree = 9
#     print(f"square of reset: {math.sqrt(numberThree)}")

#     print("------abs-----")
#     numberFour = -100
#     print(f"absolute value: {abs(numberFour)}")
#     print("----------power----")
#     numberFive = 2
#     numberSix = 3
#     print(f"power: {math.pow(numberFive,numberSix)}")
#     print(f"power: {numberFive ** numberSix}")
#     print(f"sqrt: {numberFive ** 0.5}")

#     print(f"power -{numberSix}: {numberFive ** -numberSix}")

# if __name__ == "__main__":
#     main()









#----------------BAI 3-------------------

class student:
    def __init__(self, id: int, name: str, gpa: float) -> None:
        self.id = id
        self.name = name
        self.gpa = gpa

    def registerCourse(self, course_name: str) -> None:
        print(f"{self.name} has registered for the course: {course_name}")

    def payTuition(self, amount: float) -> None:
        print(f"{self.name} has paid tuition of ${amount:.2f}")

    def __str__(self) -> str:
        return f"ID: {self.id}, Name: {self.name}, GPA: {self.gpa}"

    def display(self) -> None:
        print(self)  # This will call __str__ method

from py_compile import main
def main() -> None:
    print("------demo class object python")

    # Create student objects
    student1 = student(1, "Alice", 3.5)
    student2 = student(2, "Bob", 2.8)

    # Display student information
    student1.display()
    student2.display()

    # Register courses
    student1.registerCourse("Math")
    student2.registerCourse("Physics")

    # Pay tuition
    student1.payTuition(5000.00)
    student2.payTuition(4500.00)

if __name__ == "__main__":
    main()




class footballPlayer:
    def __init__(self, number: int, name: str, position: str, team: str) -> None:
        self.number = number    
        self.name = name
        self.position = position
        self.team = team

    def scoreGoal(self) -> None:
        print(f"{self.name} has scored a goal!")

    def assistGoal(self) -> None:
        print(f"{self.name} has assisted a goal!")

    def __str__(self) -> str:
        return f"Number: {self.number}, Name: {self.name}, Position: {self.position}, Team: {self.team}"

    def display(self) -> None:
        print(self)  # This will call __str__ method

class worldCupPlayer(footballPlayer):
    def __init__(self, number: int, name: str, position: str, team: str, country: str) -> None:
        super().__init__(number, name, position, team)
        self.country = country

    def display(self) -> None:
        print(f"Number: {self.number}, Name: {self.name}, Position: {self.position}, Team: {self.team}, Country: {self.country}")

    def scoreGoal(self) -> None:
        print(f"{self.name} from {self.country} has scored a goal in the World Cup!")

    def assistGoal(self) -> None:
        print(f"{self.name} from {self.country} has assisted a goal in the World Cup!")

    def shootPenalty(self) -> None:
        print(f"{self.name} from {self.country} is taking a penalty shot!")

    def volleyShot(self) -> None:
        print(f"{self.name} from {self.country} is taking a volley shot!")

    def dribble(self) -> None:
        print(f"{self.name} from {self.country} is dribbling the ball!")

    def passBall(self) -> None:
        print(f"{self.name} from {self.country} is passing the ball!")

    def __str__(self) -> str:
        return f"Number: {self.number}, Name: {self.name}, Position: {self.position}, Team: {self.team}, Country: {self.country}"

    def display(self) -> None:
        print(self)  # This will call __str__ method

    


def main() -> None:
    print("------demo class object python")

    # Create football player objects
    player1 = footballPlayer(10, "Lionel Messi", "Forward", "Paris Saint-Germain")
    player2 = footballPlayer(7, "Cristiano Ronaldo", "Forward", "Manchester United")

    # Display player information
    player1.display()
    player2.display()

    # Players score and assist goals
    player1.scoreGoal()
    player2.assistGoal()


if __name__ == "__main__":
    main()


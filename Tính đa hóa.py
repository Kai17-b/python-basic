class Vehicle:
    def __init__(self, name, color):
        self._name = name
        self._color = color

    def drive(self):
        print(f"{self._name} is driving at 10km/h")


class Car(Vehicle):
    def drive(self):
        print(f"{self._name} is driving at 50km/h")


def main():
    print("-----Demo Poly-----")
    #creat a vehicle object
    vehicle = Vehicle("My Vehicle", "Black")
    print(f"Vehicle name: {vehicle._name}")
    print(f"Vehicle color: {vehicle._color}")
    vehicle.drive()

    #creat a car object
    car = Car("car", "Red")
    car.drive()


# main function
if __name__ == "__main__":
    main()
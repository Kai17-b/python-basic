import math
from abc import ABC, abstractmethod
from networkx import draw

class Shape(ABC):
    def __init__(self, color: str):
        self.color = color
    
    @abstractmethod
    def get_area(self) -> float:
        pass  # lớp con cài đặt logic sau
    
    @abstractmethod
    def get_perimeter(self) -> float:
        pass  # lớp con cài đặt logic sau
    
    def describe(self) -> str:
        return f"Shape color: {self.color}"

class Draw(ABC):
    def __init__(self, border_color: str):
        self.border_color = border_color
    
    @abstractmethod
    def draw(self) -> None:
        pass  # lớp con cài đặt logic sau

class Circle(Shape, Draw):
    def __init__(self, color: str, border_color: str, radius: float):
        Shape.__init__(self, color)  # Initialize the Shape class
        Draw.__init__(self, border_color)  # Initialize the Draw class
        super().__init__(color)
        self.border_color = border_color
        if (radius <= 0): # check radius
            raise ValueError("Radius must be greater than 0")
        self.radius = radius #assign radius
    
    def get_area(self) -> float:
        return math.pi * self.radius**2
   
    def get_perimeter(self) -> float:
        return 2 * math.pi * self.radius
    
    def draw(self) -> None:
        print(f"Drawing a circle with border color: {self.border_color}")
    
    def __str__(self) -> str:
        return f"Circle with radius {self.radius}"

def main():
    print("--- Demo Abstraction---")
    circle = Circle("red", "black", 5)
    print(circle)   
    print(f"Area: {circle.get_area()}")
    print(f"Perimeter: {circle.get_perimeter()}")

    shape = Shape("blue")  # This will raise an error because Shape is abstract
    print(f"Shape description: {shape.describe()}")
    
if __name__ == "__main__":
    main()
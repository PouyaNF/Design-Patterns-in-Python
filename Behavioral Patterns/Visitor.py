from abc import ABC, abstractmethod
import math

# Element Interface
class Shape(ABC):
    @abstractmethod
    def accept(self, visitor):
        pass

# Concrete Elements
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def accept(self, visitor):
        visitor.visit_circle(self)

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def accept(self, visitor):
        visitor.visit_rectangle(self)

# Visitor Interface
class ShapeVisitor(ABC):
    @abstractmethod
    def visit_circle(self, circle):
        pass

    @abstractmethod
    def visit_rectangle(self, rectangle):
        pass

# Concrete Visitor
class AreaCalculator(ShapeVisitor):
    def visit_circle(self, circle):
        area = math.pi * circle.radius ** 2
        print(f"Circle area: {area:.2f}")

    def visit_rectangle(self, rectangle):
        area = rectangle.width * rectangle.height
        print(f"Rectangle area: {area:.2f}")

# Client code
shapes = [Circle(5), Rectangle(4, 6)]
visitor = AreaCalculator()

for shape in shapes:
    shape.accept(visitor)

# Output:
# Circle area: 78.54
# Rectangle area: 24.00
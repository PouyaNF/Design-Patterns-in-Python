from abc import ABC, abstractmethod

# Component interface
class Graphic(ABC):
    @abstractmethod
    def draw(self):
        pass

# Leaf node
class Circle(Graphic):
    def draw(self):
        print("Drawing a circle")

# Leaf node
class Square(Graphic):
    def draw(self):
        print("Drawing a square")

# Composite node
class Drawing(Graphic):
    def __init__(self):
        self.children = []

    def add(self, graphic: Graphic):
        self.children.append(graphic)

    def remove(self, graphic: Graphic):
        self.children.remove(graphic)

    def draw(self):
        for child in self.children:
            child.draw()

# Client code
circle1 = Circle()
square1 = Square()
circle2 = Circle()

group = Drawing()
group.add(circle1)
group.add(square1)

nested_group = Drawing()
nested_group.add(circle2)
nested_group.add(group)

nested_group.draw()
# Output:
# Drawing a circle
# Drawing a circle
# Drawing a square

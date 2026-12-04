class Rectangle:
    def __init__(self, length, breadth):
        self.l = length
        self.b = breadth

    def area(self):
        print("Area =", self.l * self.b)

r1 = Rectangle(20, 2)
r1.area()

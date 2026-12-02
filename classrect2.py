
class Rectangle:
    def __init__(self, length, breadth):
        self.l = length
        self.b = breadth

    def area(self):
        print("Area =", self.l * self.b)

l = int(input("Enter length: "))
b = int(input("Enter breadth: "))

r1 = Rectangle(l, b)
r1.area()

class Rectangle:
    def __init__(self, l, b):
        self.l = l
        self.b = b

    def area(self):
        return self.l * self.b

    def __lt__(self, other):
        return self.area() < other.area()

l1 = int(input("Enter length of rectangle 1: "))
b1 = int(input("Enter breadth of rectangle 1: "))

l2 = int(input("Enter length of rectangle 2: "))
b2 = int(input("Enter breadth of rectangle 2: "))

r1 = Rectangle(l1, b1)
r2 = Rectangle(l2, b2)

if r1 > r2:
    print("Rectangle 1 has greater area")
elif r2 > r1:
    print("Rectangle 2 has greater area")
    
else:
    print("Rectangle 2 and 1 has equal area")

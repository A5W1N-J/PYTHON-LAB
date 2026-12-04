class Rectangle:
    def __init__(self, l, b):
        self.__l = l
        self.__b = b

    def area(self):
        return self.__l * self.__b

    def __lt__(self, other):
        return self.area() < other.area()

r1 = Rectangle(10, 5)
r2 = Rectangle(8, 4)

if r1 > r2:
    print("Rectangle 1 has greater area")
else:
    print("Rectangle 2 has greater or equal area")

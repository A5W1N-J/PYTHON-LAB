from graphics.rectangle import area as r_area, perimeter as r_perimeter
from graphics.circle import area as c_area, perimeter as c_perimeter
from graphics.sphere import surface_area as s_area, volume as s_volume
from graphics.cuboid import surface_area as cb_area, volume as cb_volume

length = float(input("Enter length: "))
width = float(input("Enter width: "))
height = float(input("Enter height: "))
radius = float(input("Enter radius: "))

print("Rectangle Area:", r_area(length, width))
print("Rectangle Perimeter:", r_perimeter(length, width))

print("Circle Area:", c_area(radius))
print("Circle Perimeter:", c_perimeter(radius))

print("Sphere Surface Area:", s_area(radius))
print("Sphere Volume:", s_volume(radius))

print("Cuboid Surface Area:", cb_area(length, width, height))
print("Cuboid Volume:", cb_volume(length, width, height))

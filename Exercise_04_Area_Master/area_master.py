# Exercise 04 AREA MASTER

# IMPORTS
import math

# Functions
def calculate_area(shape, params):
    """shape = circle(radius), rectangle(width, height), triangle(base, height) """
    shape = shape.lower()
    if shape == "circle":
        radius = params
        area_circle = radius * radius * math.pi
        return f"The Area of the given circle is {area_circle:.2f}"
    
    elif shape == "rectangle":
        length, width = params
        area_rectangle = length * width
        return f"The Area of the given rectangle is {area_rectangle:.2f}"
    
    elif shape == "triangle":
        base, height = params
        area_triangle = 0.5 * base * height
        return f"The Area of the given triangle is {area_triangle:.2f}"
    else:
        return "Wrong shape! Cannot calculate the area."
        
# MAIN
print(calculate_area("circle", 5))
print(calculate_area("rectangle", (4, 6)))
print(calculate_area("triangle", (3, 8)))
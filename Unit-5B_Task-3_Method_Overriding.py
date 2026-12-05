class shape:
    def area(self):
        return 1.5*2
class circle(shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius
class square(shape):
    def __init__(self, length):
        self.length = length
    def area(self):
        return self.length * self.length
square = square(5)
circle = circle(3)
print(f"square area: {square.area()}")
print(f"circle area: {circle.area()}")

    
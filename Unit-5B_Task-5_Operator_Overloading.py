
class Addition:
    def __init__(self, value):
        self.value = value
    def __add__(self, other):
        return self.value + other.value
obj1 = Addition(10)
obj2 = Addition(20)
result = obj1 + obj2

print("First Value:", obj1.value)
print("Second Value:", obj2.value)
print("Addition:", result)

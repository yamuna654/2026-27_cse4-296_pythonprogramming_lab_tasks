
class Student:
    college = "NRI University"

    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)
    @classmethod
    def college_name(cls):
        print("College Name:", cls.college)
    @staticmethod
    def message():
        print("Welcome to Python Programming")
s1 = Student("Yamuna", 18)
s1.display()
Student.college_name()
Student.message()

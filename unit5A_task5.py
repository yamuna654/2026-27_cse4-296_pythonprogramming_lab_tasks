
class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks
    def get_marks(self):
        return self.__marks
    def set_marks(self, marks):
        self.__marks = marks
s1 = Student("Yamuna", 85)
print("Student Name:", s1._Student__name)
print("Original Marks:", s1.get_marks())
s1.set_marks(95)
print("Updated Marks:", s1.get_marks())

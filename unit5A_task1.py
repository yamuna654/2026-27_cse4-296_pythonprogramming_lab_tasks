
class Student:

    name = "Yamuna"
    roll_no = 101
    branch = "CSE"

    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Branch:", self.branch)
s1 = Student()
print("Name:", s1.name)
print("Roll Number:", s1.roll_no)
print("Branch:", s1.branch)
s1.display()

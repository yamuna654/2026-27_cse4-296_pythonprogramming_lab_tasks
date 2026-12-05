class person:
    def __init__(self, name):
        self.name = name

class employee(person):
    def show_role(self):
        print(self.name, "is an employee:")
class manager(employee):
    def department(self, dept):
        print(self.name, "manages", dept, "department")
mgr = manager("srinivas")
mgr.show_role()
mgr.department("CSE")
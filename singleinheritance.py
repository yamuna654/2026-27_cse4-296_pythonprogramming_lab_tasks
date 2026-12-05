class person:
    def __init__(self, name):
        self.name = name
#employe inherritance from person
class employee(person):
    def show_role(self):
        print(self.name, "is an employee:")
em = employee("yamuna")
print("name:", em.name)
em.show_role()
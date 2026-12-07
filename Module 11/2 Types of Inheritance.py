# Single Inheritance

class parent:
    def show(self):
        print("Parent Class")

class child(parent):
    pass

c = child()
c.show()
#__________________________________________________________________________________________________________________________________________________


# Multiple Inheritance

class father:
    def show1(self):
        print("Driving")

class mother:
    def show2(self):
        print("Cooking")

class child(father, mother):
    pass

c = child()
c.show1()  # Show father's method
c.show2()  # Show mother's method
#__________________________________________________________________________________________________________________________________________________


# Multilevel Inheritance

class grandfather:
    def show(self):
        print("GrandFather Class")

class father(grandfather):
    pass

class child(father):
    pass

c = child()  # Child inherits indirectly from Grandfather
c.show()
#__________________________________________________________________________________________________________________________________________________


# Hierarchical Inheritance

class Parent:
    def show(self):
        print("Parent class")

class Son(Parent):
    pass

class Daughter(Parent):
    pass

s = Son()
d = Daughter()

s.show()
d.show()
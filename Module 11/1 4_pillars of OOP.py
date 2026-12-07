# Encapsulation
# Bundling data and methods inside a class

class bank:
    def __init__(self):
        self.bankbalance = 5000  # private att

    def show(self):
        print(self.bankbalance)

b = bank()
b.show()
#__________________________________________________________________________________________________________________________________________________


# Abstraction
# Hiding implementation details and showing only essential function

class calculator:

    def square(self, n):
        return n**2

c = calculator()
print(c.square(5))  # Using the method without handling its internal logic
#__________________________________________________________________________________________________________________________________________________


# Inheritance
# Acquiring attributes and methods from another class

class parents:
    def show(self):
        print("Parent Class")

class childs(parents):  # Child inherits Parent
    pass

c = childs()
c.show()
#__________________________________________________________________________________________________________________________________________________


# Polymorphism
# Using the same method with different behaviours

class dog:
    def sound(self):
        print("Bark")

class cat:
    def sound(self):
        print("Meow")

d = dog()
c = cat()

# Same method but diff behaviour
d.sound()
c.sound()
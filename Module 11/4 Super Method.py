class parent:
    def __init__(self, name):
        self.name = name

class child(parent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

c = child("Rahul", 20)

print(c.name)
print(c.age)
class parent:
    def __init__(self, name):
        self.name = name

class child(parent):  # Uses the parent class constructor
    pass

c = child("Rahul")
print(c.name)
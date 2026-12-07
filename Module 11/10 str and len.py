class student():
    def __init__(self, name):
        self.name = name 

    def __str__(self):    # String Representation
        return self.name

    def __len__(self):    # Return length of name
        return len(self.name)

s = student("Rahul")

print(s)             # # String Representation

print(len(s))        # Return length of name
class student:
    firstname = "Rahul"
    lastname = "Kumar"

    @property
    def fullname(self):  # # Accessing method
        return self.firstname + " " + self.lastname

n = student()
print(n.fullname)
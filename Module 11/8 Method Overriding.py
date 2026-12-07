class parent:
    def show(self):
        print("Parent Class")

class child(parent):
    def show(self):              # Overriding parent method
        print("Child Class")

p = parent()
p.show()      # Parent Class

c = child()
c.show()      # Child Class
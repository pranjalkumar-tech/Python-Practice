class marks:
    def __init__(self):
        self.marks = 50


    @property
    def show(self):
        return self.marks      # Getter

    def show1(self, marks):
        self.marks = marks     # Setter

m = marks()
print(m.show)  # Getter

m.show1 = 90
print(m.show1)  # Setter

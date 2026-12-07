class marks:
    def __init__(self):
        self.marks = 50


    @property
    def show(self):
        return self.marks      # Getter

    @show.setter
    def show(self, value):
        self.marks = value   # Setter

m = marks()
print(m.show)  # Getter

m.show = 90
print(m.show)  # Setter
class animals:
    pass

class pets(animals):
    pass

class dog(pets):
    def sound(self):
        print("Bark")

d = dog()
d.sound()
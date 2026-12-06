number = int(input("Enter a number: "))

class calculator:

    @staticmethod
    def hello():
        print("Hello there!")

    def __init__(self, n):   # only required 1 parameter
        self.square = n**2
        self.cube = n**3
        self.squareroot = n** 0.5

c = calculator(number)
c.hello()
print("The square of the given number is:", c.square)
print("The cube of the given number is:", c.cube)
print("The squareroot of the given number is:", c.squareroot)
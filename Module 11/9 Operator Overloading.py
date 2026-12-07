class number:
    def __init__(self, n):
        self.n = n

    # Addition
    def __add__(self, other):
        return self.n + other.n

    # Subtraction
    def __sub__(self, other):
        return self.n - other.n

    # Multiplication
    def __mul__(self, other):
        return self.n * other.n

    # Division
    def __truediv__(self, other):
        return self.n / other.n

    # Floor division
    def __floordiv__(self, other):
        return self.n // other.n

a = int(input("Enter number 1: "))
b = int(input("Enter number 2: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor division:", a // b)
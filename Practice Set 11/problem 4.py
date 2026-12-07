class complex:
    def  __init__(self, r, i):
        self.r = r
        self.i = i

    def __add__(self, other):
        return complex(self.r + other.r, self.i + other.i)

    def __mul__(self, other):
        real_part = self.r * other.r - self.i * other.i
        imag_part = self.r * other.i + self.i * other.r
        return complex(real_part, imag_part)

    def __str__(self):
        return f"{self.r} + {self.i}i"

a = complex(1, 2)
b = complex(3, 4)

print("Addition:", a + b)
print("Multiplication:", a * b)
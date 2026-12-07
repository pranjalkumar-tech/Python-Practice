class vector:

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        result = vector(self.x + other.x, self.y + other.y, self.z + other.z)
        return result
    
    def __mul__(self, other):
        result = self.x * other.x + self.y * other.y + self.z * other.z
        return result
    
    def __str__(self):
        return f"{self.x}i + {self.y}j + {self.z}k"

    def __len__(self):
        return 3

v1 = vector(1, 2, 3)
v2 = vector(4, 5, 6)

print("Add:", v1 + v2)
print("Multiplication:", v1 * v2)
print("Lengthof v1:",len(v1))
print("Length of v2:",len(v2))
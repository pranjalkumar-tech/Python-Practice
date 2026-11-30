# Arithmetic Operators
a = 10
b = 20

print(a+b)  # Addition
print(a-b)  # Subtraction
print(a*b)  # Multiplication
print(a/b)  # Division
print(a//b)  # 	Floor division
print(a%b)  # Modulus
print(a**b)  # 	Exponentiation
#__________________________________________________________________________________________________________________________________________________


# Assignment Operators
a = 10
print(a)       # 10

a += 5
print(a)       # 15

a -= 5
print(a)       # 10

a *= 2
print(a)       # 20

a /= 2
print(a)       # 10.0

a //= 3
print(a)       # 3.0

a **= 2
print(a)       # 9.0

a %= 2
print(a)       # 1.0
#__________________________________________________________________________________________________________________________________________________


# Comparison Operators
a = 10
b = 5

print(a == b)  # False
print(a != b)  # True
print(a > b)   # True
print(a < b)   # False
print(a >= b)  # True
print(a <= b)  # False
#__________________________________________________________________________________________________________________________________________________


# Logical Operators
# AND - Returns True when both conditions are true
a = 10
b = 5

print(a > 5 and b < 10)  # True
print(a > 5 and b > 10)  # False

# or - Returns True when at least one condition is true
a = 10
b = 5

print(a > 5 or b > 10)   # True
print(a < 5 or b > 10)   # False
#__________________________________________________________________________________________________________________________________________________


# Membership Operators
a = [10, 20, 30, 40]

print(20 in a)      # True
print(50 in a)      # False
print(50 not in a)  # True
print(20 not in a)  # False
#__________________________________________________________________________________________________________________________________________________


# Identity Operators
a = [10, 20]
b = a

print(a is b)      # True
print(a is not b)  # False
#__________________________________________________________________________________________________________________________________________________


# Bitwise Operators
a = 5  # Binary: 0101
b = 3  # Binary: 0011

print(a & b)   # AND: Returns 1 if both bits are 1
print(a | b)   # OR: Returns 1 if at least one bit is 1
print(a ^ b)   # XOR: Returns 1 if both bits are different
print(~a)      # NOT: Inverts all bits, equivalent to -(a + 1)
print(a << 1)  # Left Shift: Shifts bits one position to the left
print(a >> 1)  # Right Shift: Shifts bits one position to the right
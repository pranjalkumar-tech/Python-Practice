# Positional Arguments
def subtract(a, b):
    print(a - b)

subtract(10, 5)  # 5


# Keyword Arguments
def greet(name, age):
    print(name, age)

greet(name="Harry", age=20)  # Harry 20


# Default Arguments
def greet(name, ending = "Thank You"):  # Default
    print("Hello", name)
    print(ending)

greet("Rohan", "Thanks")  # Hello Rohan Thanks

greet("Rahul")  # Hello Rahul Thank You

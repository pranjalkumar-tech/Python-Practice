# Variable Type Hint
name : str = "Rahul"
age : int = 20
salary : float = 50000.0

print(name, age, salary)
#__________________________________________________________________________________________________________________________________________________


# Function Type Hint
def sub(a: int, b: int):
    return a - b

print(sub(100, 60))
#__________________________________________________________________________________________________________________________________________________


# Advance Type Hint
# List of integer
numbers : list[int] = [10, 20, 30]

# Tuple containing a string and an integer
student: tuple[str, int] = ("Rahul", 20)

# Dictionary with string keys and integer values
marks: dict[str, int] = {"Rahul": 90, "Aman": 85}

# Can be an integer or a string
ID: int | str = "ID123"

print(numbers)
print(student)
print(marks)
print(ID)
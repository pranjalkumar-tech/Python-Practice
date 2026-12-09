try:
    age = int(input("Enter your age: "))

    if age <= 0:  # Raising an error
        raise ValueError("Age cannot be negative or zero")

    print(age)

except Exception as e:
    print(e)
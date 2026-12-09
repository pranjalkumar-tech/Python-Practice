try:
    n = int(input("Enter a number: "))
    print(10/n)

except ValueError:
    print("Invalid Input")  # ValueError

except ZeroDivisionError:
    print("Cannot divide by Zero")  # ZeroDivisionError

except Exception:
    print("Something went wrong")

# try - except
try:
    n = int(input("Enter a number: "))
    print("You enter correct input:", n)
except:
    print("Invalid Input")

print("Thank You")

# except Exception as e
try:
    n = int(input("Enter a number: "))
    print("You enter correct input:", n)
except Exception as e:
    print("Invalid Input")
    print(e)
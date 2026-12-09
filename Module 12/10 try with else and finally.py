# try with else
try:
    n = int(input("Enter a number: "))
    print("You enter correct input:", n)

except Exception as e:
    print(e)

else:                        # runs if try is successful
    print("You entered:", n)
#__________________________________________________________________________________________________________________________________________________


# try with finally
try:
    n = int(input("Enter a number: "))
    print("You enter correct input:", n)

except Exception as e:
    print(e)

finally:                           # always runs
    print("Program completed")
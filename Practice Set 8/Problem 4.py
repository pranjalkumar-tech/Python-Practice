def natural(n):

    i = 1
    s = 0

    while i <= n:
        s += i
        i += 1
    return s

n = int(input("enter a number: "))

print("The sum of natural numbers: ", natural(n))
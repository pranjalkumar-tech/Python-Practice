from functools import reduce

l = [1, 2, 3, 4, 5]


# Map Function
square = lambda x: x*x

squarelist = map(square, l)  # Apply square function to every element
print(list(squarelist))
#_______________________________________________________________________________________________________________________________________________


# Filter Function
def even(n):
    return (n % 2 ==0)

onlyeven = filter(even, l)
print(list(onlyeven))
#_______________________________________________________________________________________________________________________________________________


# Reduced Function
def mul(a, b):
    return (a*b)

multiply = reduce(mul, l)
print(multiply)
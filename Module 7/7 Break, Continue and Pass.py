# break
for i in range(1, 100):
    if i == 35:
        break      # exit the loop after 33
    print(i)


# continue
for i in range(1, 100):
    if i == 35:
        continue   # skip only 35
    print(i)


# pass
for i in range(645):
    pass              # allow to skip above(for loop) function
i = 0
while i < 45:
    print(i)
    i += 1
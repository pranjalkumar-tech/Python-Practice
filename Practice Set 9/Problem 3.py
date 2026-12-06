def generatetable(n):

    with open(f"Tables/Table {n}.txt", "w") as file:
        for i in range(1, 11):
            file.write(f"{n} * {i} = {n*i}\n")

for i in range(1, 21):
    generatetable(i)
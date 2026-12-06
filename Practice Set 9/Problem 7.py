with open("log.txt", "r") as file:
    lines = file.readlines()

line_no = 1
for line in lines:
    if "Python" in line:
        print("Yes, it is in log file and in line: ", line_no)
        break
    line_no += 1

else:
    print("It is not in log file")
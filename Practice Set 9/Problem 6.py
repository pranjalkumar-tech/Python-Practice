with open("log.txt", "r") as file:
    content = file.read()

if "Python" in content:
    print("Yes, it is in log file")
else:
    print("It is not in log file")
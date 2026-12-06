with open("poem.txt","r") as file:
    content = file.read()

    if "Twinkle" in content:
        print("Yes, Twinkle is present in poem.txt")
    else:
        print("No, its not present in poem.txt")
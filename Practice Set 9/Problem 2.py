import random

def game():
    return random.randint(1, 100)

score = game()
print("Your score: ", score)

with open("Hiscore.txt", "r") as file:
    hiscore = file.read()
    if hiscore != "":
        hiscore = int(hiscore)
    else:
        hiscore = 0

if hiscore < score:
    with open("hiscore.txt", "w") as file:
        file.write(str(score))
        print("New High Score")
else:
    ("Previous high score:", hiscore)
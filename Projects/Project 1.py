# Snake, Water and Gun Game

import random  # Imports random module

print('''Welcom to Snake, Water and Gun Game:
For snake, enter s
For water, enter w
For gun, enter g''')  # Displays game instructions

computer_dict = {1: "Snake", 2: "Water", 3: "Gun"}  # Maps numbers to choices
computer = random.choice([1, 2, 3])  # Picks a random number

you_dict = {"s": "Snake", "w": "Water", "g": "Gun"}  # Maps letters to choices
you_dict2 = {"Snake": 1, "Water": 2, "Gun": 3}  # Maps choices to numbers
you = input("Enter your choice: ")  # Takes user input

you1 = you_dict[you]  # Converts letter to choice
you2 = you_dict2[you1]  # Converts choice to number

print("Your choice:", you1)  # Displays user's choice
print("Computer choice:", computer_dict[computer])  # Displays computer's choice

if computer == you2:  # Checks if both choices are same
    print("Its a tie!")
else:  # Checks winning and losing conditions
    if computer == 1 and you2 == 2:  # Snake beats Water
        print("You Lose!")
    elif computer == 2 and you2 == 3:  # Water beats Gun
        print("You Lose!")
    elif computer == 3 and you2 == 1:  # Gun beats Snake
        print("You Lose!")
    elif computer == 2 and you2 == 1:  # Snake beats Water
        print("You Win!")
    elif computer == 3 and you2 == 2:  # Water beats Gun
        print("You Win!")
    elif computer == 1 and you2 == 3:  # Gun beats Snake
        print("You Win!")
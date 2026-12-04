# Snake, Water and Gun Game

import random  # Imports random module


print('''Welcome to the Snake, Water and Gun Game!

Rules:
- The game consists of 5 rounds.
- Win more rounds than the computer to win the game.
- Each win earns 1 point.
- A tie earns no points.

For Snake, enter s
For Water, enter w
For Gun, enter g

Let's begin!
''')  # Displays game instructions


score_comp = []  # Stores computer points
score_you = []  # Stores user points


def game():  # Plays a single round
    computer_dict = {1: "Snake", 2: "Water", 3: "Gun"}  # numbers to choices
    computer = random.choice([1, 2, 3])  # Picks a random number

    you_dict = {"s": "Snake", "w": "Water", "g": "Gun"}  # letters to choices
    you_dict2 = {"Snake": 1, "Water": 2, "Gun": 3}  # choices to numbers
    you = input("Enter your choice: ")  
    print("")  # Adds a blank line

    you1 = you_dict[you]  # Converts letter to choice
    you2 = you_dict2[you1]  # Converts choice to number

    print("Your choice:", you1) 
    print("Computer's choice:", computer_dict[computer]) 
    print("")

    if computer == you2:  # Checks for a tie
        print("This round is a tie!")

    else:  # Checks winning and losing conditions
        if computer == 1 and you2 == 2:  # Snake beats Water
            print("You lost this round!")
            score_comp.append(1)  # Awards computer a point
        elif computer == 2 and you2 == 3:  # Water beats Gun
            print("You lost this round!")
            score_comp.append(1)
        elif computer == 3 and you2 == 1:  # Gun beats Snake
            print("You lost this round!")
            score_comp.append(1)
        elif computer == 2 and you2 == 1:  # Snake beats Water
            print("You won this round!")
            score_you.append(1)  
        elif computer == 3 and you2 == 2:  # Water beats Gun
            print("You won this round!")
            score_you.append(1)
        elif computer == 1 and you2 == 3:  # Gun beats Snake
            print("You won this round!")
            score_you.append(1)

    print("|-----------------------|")  # Separates rounds
    print("")


def game_round():  # Manages game rounds
    for i in range(1, 6):  
        if i == 5:  
            print("Final Round:")
        else:
            print("Round:", i) 
        game()  


def score():  # Calculates the final result
    comp = len(score_comp)  # Counts computer wins
    you = len(score_you)  # Counts user wins

    print("\n|----- Final Score -----|")
    print("Computer's score:", comp)
    print("Your score:", you)

    if comp == you:  
        print("The game ends in a tie!")
    elif comp > you: 
        print("The computer wins the game!")
    else:  
        print("You win the game!")


game_round()  # Starts the game
score()  # Displays the final result
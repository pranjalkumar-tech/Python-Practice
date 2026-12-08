# Guess the Number Game

import random

# Generate a random number between 1 and 100
n = random.randint(1, 100)

# Welcome message and game rules
print('''Welcome to Guess the Number Game

GAME RULES:
1. Guess a number between 1 and 100.
2. You have only 5 attempts.
3. You will receive hints after incorrect guesses.
4. Guess correctly before running out of attempts.

Good Luck! Let's begin!\n''')

guess = 5   # Remaining attempts
attempts = 0  # Attempts used
a = -1      # Player's guessed number

# Continue until the player wins or runs out of attempts
while a != n and guess != 0:

    a = int(input("Guess the number: "))
    print("")

    # Update attempt counters
    guess -= 1
    attempts += 1

    # If the guessed number is higher
    if a > n and guess != 0:
        print("Lower number please!")
        print(f"You only have {guess} attempts left\n")

    # If the guessed number is lower
    elif a < n and guess != 0:
        print("Higher number please!")
        print(f"You only have {guess} attempts left\n")

    # If the guessed number is correct
    elif a == n:
        print("Congratulations! You won the game!")
        print(f"You guessed the correct number in {attempts} attempts\n")

# Check if the player lost
if a != n and guess == 0:
    print("Game Over! You lost the game.")
    print(f"The correct number was {n}\n")

print("Thank you for playing!")
EASY_LEVEL_TURNS = 5
HARD_LEVEL_TURNS = 10

from art import logo
import random
level = ""
guess_remaining = 0
rand_num = random.randint(1, 100)
# print(rand_num)

def ask_for_guess(num_of_guess):
    global rand_num
    print(f"You have {num_of_guess} attempts remaining to guess the number.")
    player_guess = int(input("Make a guess: \n"))

    if player_guess == rand_num:
        return True
    elif player_guess > rand_num:
        print("Too high.")
        return False
    else:
        print("Too low")
        return False

print(logo)
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

while level != "easy" and level != "hard":
    level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if level != "easy" and level != "hard":
        print("Invalid input.")
    elif level == "easy":
        guess_remaining = HARD_LEVEL_TURNS
    else:
        guess_remaining = EASY_LEVEL_TURNS

while guess_remaining > 0:
    if ask_for_guess(guess_remaining):
        print(f"You got it! The answer was {rand_num}.")
        guess_remaining = 0
    else:
        guess_remaining -= 1
        # print(f"{guess_remaining} guesses left.")
        if guess_remaining > 0:
            print("Guess again.")
        else:
            print("You've run of guesses. Refresh the page to run again.")


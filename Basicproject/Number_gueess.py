# Python Guessing Game

import random

lowest_num = 1
highest_num = 100
guesses = 0

answer = random.randint(lowest_num, highest_num)

is_running = True

print("Welcome to Python Number Guessing Game!")
print(f"Select a number between {lowest_num} and {highest_num}")
print(answer)
while is_running:

    guess = input("Enter your guess number: ")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < lowest_num or guess > highest_num:
            print(f"Please select a number between {lowest_num} and {highest_num}")

        elif guess < answer:
            print("Too Low! Try again!")

        elif guess > answer:
            print("Too High! Try again!")

        else:
            print(f"Correct! The answer was {answer}")
            print(f"Number of guesses: {guesses}")

            is_running = False

    else:
        print("INVALID GUESS!")
        print(f"Please select a number between {lowest_num} and {highest_num}")
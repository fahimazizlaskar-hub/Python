# ==========================================
# Number Guessing Game
# Created by Fahim Aziz Laskar
# ==========================================

import random

print("=" * 50)
print("🎯 Welcome to the Number Guessing Game!")
print("=" * 50)

print("\nI have selected a number between 1 and 100.")
print("Can you guess it?\n")

secret_number = random.randint(1, 100)

attempts = 0

while True:

    guess = int(input("Enter your guess: "))

    attempts += 1

    if guess < secret_number:
        print("📉 Too Low! Try Again.\n")

    elif guess > secret_number:
        print("📈 Too High! Try Again.\n")

    else:
        print("\n🎉 Congratulations!")
        print("You guessed the correct number:", secret_number)
        print("Total Attempts:", attempts)
        break
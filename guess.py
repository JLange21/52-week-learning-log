import random

secret = random.randint(1, 50)
guess = 0

while guess != secret:
    guess = int(input("Guess a number 1-50: "))
    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print("You win!")
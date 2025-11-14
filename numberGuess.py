import random

answer = random.randint(1,100)
guess = int(input("Guess a number from 1 to 100 "))

while guess != answer:
    if guess > answer:
        print("Thats too high")
        guess = int(input("Guess a number from 1 to 100 "))
    elif guess < answer:
        print("Thats too low")
        guess = int(input("Guess a number from 1 to 100 "))
if guess == answer:
    print("Congrats, you got it")


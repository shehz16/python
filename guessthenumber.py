import random


secret_number = random.randint(1, 100)
guess = 0
attempts = 0


print("I am thinking of a number between 1 and 100. Can you guess what it is?")


while guess != secret_number and attempts < 5:
   guess = int(input("Enter your guess: "))
   attempts += 1


   if guess < secret_number:
       print("Too low! Try again.")
   elif guess > secret_number:
       print("Too high! Try again.")
   elif guess == secret_number:
       print("Congratulations! You've guessed the number in", attempts, "attempts.")


print("The secret number was:", secret_number)

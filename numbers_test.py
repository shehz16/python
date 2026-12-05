print("===Welcome to the number guessing game===")
print("You have 5 attempts to guess the number between 1 and 50")


secret_number = 27
attempts = 0
guess = 0

print("Please enter your guess:")
guess = int(input())

if guess == secret_number:
    print("Congratulations! You've guessed the number correctly.")
else:
    attempts += 1
    while attempts < 5:
        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        
        print("Please enter your guess:")
        guess = int(input())
        attempts += 1
        
        if guess == secret_number:
            print("Congratulations! You've guessed the number correctly.")
            break
    else:
        print("Sorry, you've used all your attempts. The secret number was:", secret_number)
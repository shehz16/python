import random

words = ["python", "programming", "computer", "algorithm", "function"]
words = random.choice(words)
guessed =  ["_" for _ in words]
attempts = 6

print("Welcome to the Word Guessing Game!")
while attempts > 0 and "_" in guessed:
    print(" ".join(guessed))
    guess = input("Guess a letter: ").lower()
    if guess in words:
        for index, letter in enumerate(words):
            if letter == guess:
                guessed[index] = guess
    else:
        attempts -= 1
        print(f"Wrong guess! You have {attempts} attempts left.")

if "_" not in guessed:
    print("Congratulations! You guessed the word.")
else:
    print(f"Game over! The word was '{words}'.")
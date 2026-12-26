import random

words = ["python", "laptop", "garden", "rocket", "planet"]
MAX_WRONG = 6

secret = random.choice(words)
guessed = []  # every letter tried so far
wrong = 0

print("Welcome to Hangman!")
print(f"Guess the word one letter at a time. You can make {MAX_WRONG} wrong guesses.")

while wrong < MAX_WRONG:
    # Show guessed letters and hide the rest
    display = ""
    for letter in secret:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Guessed letters:", ", ".join(guessed))
    print("Wrong guesses left:", MAX_WRONG - wrong)

    if "_" not in display:
        print("\nYou win! The word was:", secret)
        break

    guess = input("Enter a letter: ").strip().lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
    elif guess in guessed:
        print("You already guessed that letter.")
    else:
        guessed.append(guess)
        if guess in secret:
            print("Correct!")
        else:
            wrong += 1
            print("Wrong!")
else:
    # Runs only if the loop ends without a break
    print("\nGame over! The word was:", secret)

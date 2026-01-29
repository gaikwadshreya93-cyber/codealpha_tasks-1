# ...existing code...
import random
import sys

WORDS = ["python", "banana", "hangman", "guitar", "planet"]
MAX_INCORRECT = 6

def display_progress(word, guessed):
    return " ".join(letter if letter in guessed else "_" for letter in word)

def get_guess(already_guessed):
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if guess == "":
            print("Please enter a letter.")
            continue
        if len(guess) != 1 or not guess.isalpha():
            print("Enter a single alphabetic character.")
            continue
        if guess in already_guessed:
            print("You've already guessed that letter.")
            continue
        return guess

def main():
    word = random.choice(WORDS)
    guessed = set()
    incorrect = 0

    print("Welcome to Hangman!")
    while incorrect < MAX_INCORRECT and any(ch not in guessed for ch in word):
        print("\nWord:", display_progress(word, guessed))
        print(f"Incorrect guesses: {incorrect}/{MAX_INCORRECT}")
        guess = get_guess(guessed)
        guessed.add(guess)

        if guess in word:
            print(f"Good: '{guess}' is in the word.")
        else:
            incorrect += 1
            print(f"Sorry: '{guess}' is not in the word.")

    if all(ch in guessed for ch in word):
        print("\nCongratulations — you guessed the word:", word)
    else:
        print("\nGame over. The word was:", word)

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nExiting.")
        sys.exit(0)
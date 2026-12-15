print("================================")
print("       HANGMAN WORD GAME")
print("================================")

print("Welcome to Hangman Game!")
import random

words = ["apple", "mango", "tiger", "python", "school"]

secret_word = random.choice(words)

guessed_letters = []

attempts = 6
hangman_stages = [
    """
     +---+
         |
         |
         |
    ========
    """,
    """
     +---+
     O   |
         |
         |
    ========
    """,
    """
     +---+
     O   |
     |   |
         |
    ========
    """,
    """
     +---+
     O   |
    /|   |
         |
    ========
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
    ========
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
    ========
    """
]
while attempts > 0:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Attempts left:", attempts)

    if "_" not in display_word:
        print("You Won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one letter!")

    elif guess in guessed_letters:
        print("Already guessed!")

    else:
        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            attempts -= 1
            print(hangman_stages[6 - attempts])
if attempts == 0:
    print("Game Over!")
    print("The word was:", secret_word)
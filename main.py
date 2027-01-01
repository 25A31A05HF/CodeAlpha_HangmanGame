from words import select_word
from display import display_word
from game import get_guess, check_guess

secret_word = select_word()

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("Welcome to Hangman Game!")

while wrong_guesses < max_attempts:

    display_word(secret_word, guessed_letters)

    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! YOU WON!")
        break

    guess = get_guess(guessed_letters)

    if guess is None:
        continue

    guessed_letters.append(guess)

    if check_guess(secret_word, guess):
        print("Correct!")
    else:
        wrong_guesses += 1
        print("Incorrect attempts:", wrong_guesses)

else:
    print("GAME OVER!")
    print("You have used all 6 attempts.")
    print("The correct word was:", secret_word)
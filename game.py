def get_guess(guessed_letters):

    guess = input("Enter a letter: ").strip().lower()

    if len(guess) != 1:
        print("Please enter only one letter!")
        return None

    if not guess.isalpha():
        print("Please enter an alphabet only!")
        return None

    if guess in guessed_letters:
        print("You already guessed this letter!")
        return None

    return guess
def check_guess(secret_word, guess):

    if guess in secret_word:
        print("Correct guess!")
        return True

    else:
        print("Wrong guess!")
        return False
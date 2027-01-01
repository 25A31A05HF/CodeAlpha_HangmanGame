# CodeAlpha Hangman Game

## Project Overview

Hangman is a simple console-based word guessing game developed using Python as part of the **CodeAlpha Python Programming Internship**.

In this game, the computer randomly selects a word from a predefined list of five words. The player must guess the hidden word by entering one letter at a time.

The player is allowed a maximum of six incorrect guesses. The game ends when the player successfully guesses the word or uses all six incorrect attempts.

## Features

- Random selection of words from a predefined list.
- Five predefined words.
- Maximum of six incorrect attempts.
- Displays hidden letters using underscores.
- Reveals correctly guessed letters.
- Accepts uppercase and lowercase inputs.
- Validates user input.
- Prevents repeated guesses.
- Displays winning and game-over messages.
- Simple and interactive console interface.

## Technologies Used

- **Programming Language:** Python 3
- **Code Editor:** Visual Studio Code
- **Version Control:** Git and GitHub

## Python Concepts Used

This project demonstrates the following Python concepts:

- Variables and data types
- Strings and lists
- Functions
- Random module
- While loops
- For loops
- If-else statements
- User input and validation
- Conditional statements
- Return statements

## Project Structure

```text
CodeAlpha_HangmanGame/
│
├── main.py
├── words.py
├── game.py
├── display.py
├── README.md
└── .gitignore
```

### File Descriptions

| File         | Description                                                           |
| ------------ | --------------------------------------------------------------------- |
| `main.py`    | Main file that controls the game execution.                           |
| `words.py`   | Contains the predefined word list and random word selection function. |
| `game.py`    | Handles user input validation and guess checking logic.               |
| `display.py` | Displays hidden and correctly guessed letters.                        |
| `README.md`  | Contains project documentation and instructions.                      |
| `.gitignore` | Specifies files and folders Git should ignore.                        |

## How to Run the Project

### Prerequisites

- Python 3 installed on your system.
- Visual Studio Code (recommended).

### Step 1: Clone the Repository

Open your terminal and execute:

```bash
git clone https://github.com/25A31A05HF/CodeAlpha_HangmanGame.git
```

### Step 2: Navigate to the Project Folder

```bash
cd CodeAlpha_HangmanGame
```

### Step 3: Run the Game

Execute the following command:

```bash
python main.py
```

### Step 4: Start Playing

Enter one alphabet at a time to guess the hidden word.

## Game Rules

1. The computer randomly selects a word from the predefined list.
2. The selected word is displayed as underscores.
3. Enter one alphabet at a time to guess the word.
4. Correct guesses reveal the corresponding letters.
5. Incorrect guesses increase the mistake count.
6. Repeated letters and invalid inputs are not accepted.
7. The player wins by guessing all the letters correctly.
8. The game ends after six incorrect guesses.

## Sample Output

```text
Welcome to Hangman Game!

_ _ _ _ _ _

Enter a letter: c
Correct guess!

c _ _ _ _ _

Enter a letter: o
Correct guess!

c o _ _ _ _

Enter a letter: a
Wrong guess!

Incorrect attempts: 1

Congratulations! YOU WON!
```

*Note: The sample output is illustrative. Actual results depend on the randomly selected word and the player's guesses.*

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing a Python console-based application.
- Implementing random word selection.
- Working with loops and conditional statements.
- Creating and using functions.
- Handling user input and validation.
- Organizing Python code into multiple modules.
- Testing and debugging a Python application.

## Internship Information

**Internship Organization:** CodeAlpha

**Domain:** Python Programming

**Project:** Hangman Game

**Developed as part of the CodeAlpha Python Programming Internship.**

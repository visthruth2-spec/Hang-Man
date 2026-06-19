# game.py

import random
from words import WORDS


class Hangman:
    """Class to manage the Hangman game."""

    # Different stages of the Hangman drawing
    HANGMAN_PICS = [
        """
          -----
          |   |
              |
              |
              |
              |
        =========
        """,

        """
          -----
          |   |
          O   |
              |
              |
              |
        =========
        """,

        """
          -----
          |   |
          O   |
          |   |
              |
              |
        =========
        """,

        """
          -----
          |   |
          O   |
         /|   |
              |
              |
        =========
        """,

        """
          -----
          |   |
          O   |
         /|\\  |
              |
              |
        =========
        """,

        """
          -----
          |   |
          O   |
         /|\\  |
         /    |
              |
        =========
        """,

        """
          -----
          |   |
          O   |
         /|\\  |
         / \\  |
              |
        =========
        """
    ]

    def __init__(self):
        """Initialize the game."""
        self.word = random.choice(WORDS)
        self.guessed_letters = []
        self.wrong_guesses = 0
        self.max_attempts = 6

    def display_game(self):
        """Display current game status."""

        print(self.HANGMAN_PICS[self.wrong_guesses])

        # Display word with hidden letters
        displayed_word = ""

        for letter in self.word:
            if letter in self.guessed_letters:
                displayed_word += letter + " "
            else:
                displayed_word += "_ "

        print("Word:", displayed_word)
        print("Used letters:", " ".join(self.guessed_letters))
        print("Remaining attempts:",
              self.max_attempts - self.wrong_guesses)

    def guess_letter(self, letter):
        """Process user's guessed letter."""

        if letter in self.guessed_letters:
            print("You already guessed that letter.")
            return

        self.guessed_letters.append(letter)

        if letter not in self.word:
            self.wrong_guesses += 1
            print("Wrong guess!")
        else:
            print("Correct guess!")

    def is_won(self):
        """Check if player has guessed all letters."""

        for letter in self.word:
            if letter not in self.guessed_letters:
                return False
        return True

    def is_lost(self):
        """Check if player has no attempts left."""

        return self.wrong_guesses >= self.max_attempts
# main.py

from game import Hangman


def show_instructions():
    """Display game instructions."""

    print("\n========== HANGMAN GAME ==========")
    print("Guess the hidden word one letter at a time.")
    print("You have 6 incorrect attempts.")
    print("Enter only one alphabet letter.")
    print("Good luck!")
    print("===================================\n")


def play_game():
    """Main game loop."""

    game = Hangman()

    while True:

        game.display_game()

        guess = input("\nEnter a letter: ").lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Enter only one letter.")
            continue

        game.guess_letter(guess)

        if game.is_won():
            print("\nCongratulations! You won.")
            print("The word was:", game.word)
            break

        if game.is_lost():
            game.display_game()
            print("\nGame Over! You lost.")
            print("The correct word was:", game.word)
            break


def main():
    """Controls restarting the game."""

    show_instructions()

    while True:
        play_game()

        choice = input(
            "\nDo you want to play again? (y/n): "
        ).lower()

        if choice != "y":
            print("Thank you for playing Hangman!")
            break


if __name__ == "__main__":
    main()
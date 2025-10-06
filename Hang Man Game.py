import random

def display_hangman(attempts):
    """Visual representation of the hangman's progress"""
    stages = [
        """
           -----
           |   |
           O   |
          /|\  |
          / \  |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\  |
          /    |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\  |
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
           |   |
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
               |
               |
               |
               |
        =========
        """
    ]
    return stages[attempts]


def hangman():
    # Categories of words to choose from
    word_categories = {
        "Programming": ["python", "javascript", "algorithm", "variable", "function"],
        "Animals": ["elephant", "kangaroo", "alligator", "butterfly", "chameleon"],
        "Countries": ["canada", "australia", "brazil", "japan", "egypt"]
    }

    # Let player choose a category
    print("Welcome to Hangman!")
    print("Choose a category:")
    categories = list(word_categories.keys())
    for i, category in enumerate(categories, 1):
        print(f"{i}. {category}")

    while True:
        try:
            choice = int(input("Enter category number: "))
            if 1 <= choice <= len(categories):
                selected_category = categories[choice - 1]
                break
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Please enter a number.")

    # Select a random word from the chosen category
    secret_word = random.choice(word_categories[selected_category])

    # Game variables
    guessed_letters = []  # Letters the player has guessed
    word_completion = "_" * len(secret_word)  # Word display with underscores
    guessed = False  # Track if word has been guessed
    attempts = 6  # Number of allowed wrong guesses

    print(f"\nCategory: {selected_category}")
    print("Guess the word! You have 6 attempts to save the hangman.")
    print(display_hangman(attempts))
    print(word_completion)
    print("\n")

    # Game loop
    while not guessed and attempts > 0:
        guess = input("Please guess a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
        elif guess in guessed_letters:
            print("You already guessed that letter.")
        else:
            guessed_letters.append(guess)

            if guess in secret_word:
                print(f"Good job, '{guess}' is in the word!")

                # Update word completion display
                word_as_list = list(word_completion)
                indices = [i for i, letter in enumerate(secret_word) if letter == guess]
                for index in indices:
                    word_as_list[index] = guess
                word_completion = "".join(word_as_list)

                # Check if word is completely guessed
                if "_" not in word_completion:
                    guessed = True
            else:
                print(f"Sorry, '{guess}' is not in the word.")
                attempts -= 1
                print(f"Oh no! The hangman is closer to his fate.")

        # Display game status
        print(display_hangman(attempts))
        print(word_completion)
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        print(f"Attempts left: {attempts}\n")

    # Game outcome
    if guessed:
        print("Congratulations, you saved the hangman! 🎉")
        print(f"You correctly guessed: {secret_word.upper()}")
    else:
        print("Game over! The hangman couldn't be saved. 💀")
        print(f"The word was: {secret_word.upper()}")



hangman()
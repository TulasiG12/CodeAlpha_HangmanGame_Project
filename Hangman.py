
import random

def hangman():
    # List of words to choose
    words = ['program', 'development', 'hangmangame', 'python', 'computer']
    # Randomly select a word
    word_to_guess = random.choice(words)
    guessed_letters = []
    attempts = 6  # Number of allowed incorrect attempts

    print("Welcome to Hangman!")
    print("_ " * len(word_to_guess))  # Display underscores for each letter in the word

    while attempts > 0:
        guess = input("Guess a letter: ").lower()

        # Check if the input is a single letter
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        # Check if the letter has already been guessed
        if guess in guessed_letters:
            print("You've already guessed that letter. Try again.")
            continue

        guessed_letters.append(guess)

        # Check if the guessed letter is in the word
        if guess in word_to_guess:
            print("Good guess!")
        else:
            attempts -= 1
            print(f"Wrong guess! You have {attempts} attempts left.")

        # Display the current state of the word
        current_state = ''.join([letter if letter in guessed_letters else '_' for letter in word_to_guess])
        print(' '.join(current_state))

        # Check if the player has guessed the word
        if '_' not in current_state:
            print("Congratulations! You've guessed the word:", word_to_guess)
            break
    else:
        print("Sorry, you've run out of attempts. The word was:", word_to_guess)

# Run the game
if __name__ == "__main__":
    hangman()



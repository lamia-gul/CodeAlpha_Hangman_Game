import random

def play_hangman():
    # Setup: Predefined words and game variables
    words = ["python", "vscode", "coding", "logic", "script"]
    secret_word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    print("--- Welcome to Hangman! ---")
    print(f"I'm thinking of a {len(secret_word)} letter word.")

    # Main Game Loop
    while incorrect_guesses < max_attempts:
        # Display the current state of the word
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print(f"\nWord: {display_word}")
        print(f"Attempts remaining: {max_attempts - incorrect_guesses}")
        
        # Check if player has won
        if "_" not in display_word:
            print("Congratulations! You guessed the word!")
            break

        # Get user input
        guess = input("Guess a letter: ").lower()

        # Validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue
        
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try something else!")
            continue

        # Process the guess
        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Nice! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not there.")

    # Game Over check
    if incorrect_guesses == max_attempts:
        print(f"\nGame Over! You've run out of attempts.")
        print(f"The word was: {secret_word}")

if __name__ == "__main__":
    play_hangman()
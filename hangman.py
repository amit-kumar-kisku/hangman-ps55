import os
import random

WORDS = ["python", "banana", "planet", "guitar", "library",
         "computer", "castle", "rainbow", "rocket", "diamond",
         "puzzle", "forest", "journey", "adventure", "mountain"]
MAX_WRONG = 6
HIGH_SCORE_FILE = "highscore.txt"

HANGMAN_STAGES = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
    """,
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
    """,
]

def load_highest_score():
    # Create file at start so it is always visible in VS Code
    if not os.path.exists(HIGH_SCORE_FILE):
        with open(HIGH_SCORE_FILE, "w") as file:
            file.write("0")
        return 0
    try:
        with open(HIGH_SCORE_FILE, "r") as file:
            return int(file.read().strip())
    except (FileNotFoundError, ValueError):
        return 0

def save_highest_score(score):
    with open(HIGH_SCORE_FILE, "w") as file:
        file.write(str(score))

def choose_word():
    return random.choice(WORDS)

def show_progress(secret, guessed):
    # PS format: Progress: p _ _ _ _ _
    return "Progress: " + " ".join(l if l in guessed else "_" for l in secret)

def is_valid_guess(guess):
    return len(guess) == 1 and guess.isalpha()

def show_welcome():
    print("=" * 32)
    print("  Welcome to Hangman Game!")
    print("=" * 32)
    print("Guess the word letter by letter.")
    print("You have 6 wrong guesses. Good luck!")
    print("-" * 32)
    print()

def play_game(current_score, highest_score):
    secret_word = choose_word()
    guessed = set()
    wrong = 0

    print("\n" + HANGMAN_STAGES[wrong].lstrip("\n").rstrip() + "\n")
    print(show_progress(secret_word, guessed))
    print(f"Score: {current_score} | Highest Score: {highest_score}")

    while wrong < MAX_WRONG:
        if set(secret_word) <= guessed:
            break

        guess = input("Guess a letter: ").strip().lower()

        if not is_valid_guess(guess):
            print("Invalid input. Enter a single letter.")
            continue

        if guess in guessed:
            print(f"You already guessed '{guess}'. Try another letter.")
            continue

        guessed.add(guess)

        if guess in secret_word:
            count = secret_word.count(guess)
            earned = count * 10
            current_score += earned
            if current_score > highest_score:
                highest_score = current_score
                save_highest_score(highest_score)
            print(f"{guess}: Correct - appears {count} time(s), +{earned} points")
        else:
            wrong += 1
            print(f"{guess}: Wrong ({wrong}/{MAX_WRONG})")
            print("\n" + HANGMAN_STAGES[wrong].lstrip("\n").rstrip() + "\n")

        print(show_progress(secret_word, guessed))
        print(f"Score: {current_score} | Highest Score: {highest_score}")

        if set(secret_word) <= guessed:
            print(f"You won! The word was {secret_word}.")
            print(f"Score: {current_score} | Highest Score: {highest_score}")
            return current_score, highest_score

    if not (set(secret_word) <= guessed):
        print(f"Game Over! The word was {secret_word}.")
        print(f"Score: {current_score} | Highest Score: {highest_score}")
        return current_score, highest_score

    return current_score, highest_score

def main():
    show_welcome()
    current_score = 0
    highest_score = load_highest_score()

    while True:
        current_score, highest_score = play_game(current_score, highest_score)
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()

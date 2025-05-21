from english_words import english_words_lower_alpha_set
import random
from colorama import Fore, Style, init

# Initialize colorama
init()

def get_five_letter_words():
    """Get all 5-letter words from the english_words set."""
    return [word for word in english_words_lower_alpha_set if len(word) == 5]

def check_word(guess, target):
    """Check the guess against the target word and return status for each letter."""
    status = ["grey"] * 5
    
    # First pass: mark correct positions (green)
    for i in range(5):
        if guess[i] == target[i]:
            status[i] = "green"
    
    # Second pass: mark correct letters in wrong positions (yellow)
    for i in range(5):
        if status[i] != "green":
            if guess[i] in target:
                status[i] = "yellow"
    
    return status

def display_word(word, status):
    """Display the word with appropriate colors based on status."""
    for i in range(5):
        if status[i] == "green":
            print(Fore.GREEN + word[i], end="")
        elif status[i] == "yellow":
            print(Fore.YELLOW + word[i], end="")
        else:
            print(Style.RESET_ALL + word[i], end="")
    print(Style.RESET_ALL)

def play_wordle():
    words = get_five_letter_words()
    target_word = random.choice(words)
    max_attempts = 6
    attempts = 0
    
    print("\nWelcome to Bootleg Wordle!")
    print("Guess the 5-letter word in 6 attempts.")
    print("Green = correct letter, correct position")
    print("Yellow = correct letter, wrong position")
    print("Grey = letter not in word")
    
    while attempts < max_attempts:
        guess = input(f"\nAttempt {attempts + 1}/{max_attempts}: ").lower()
        
        if len(guess) != 5:
            print("Please enter a 5-letter word!")
            continue
            
        if guess not in words:
            print("Not in word list! Try again.")
            continue
            
        status = check_word(guess, target_word)
        display_word(guess, status)
        
        if guess == target_word:
            print(f"\nCongratulations! You won in {attempts + 1} attempts!")
            return
            
        attempts += 1
    
    print(f"\nGame Over! The word was {target_word}")

if __name__ == "__main__":
    play_wordle() 
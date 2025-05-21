import random

def play_number_guess():
    secret_number = random.randint(1, 10)
    guess_count = 0
    guess_limit = 3
    
    print("Welcome to Number Guessing Game!")
    print("I'm thinking of a number between 1 and 10.")
    print(f"You have {guess_limit} attempts to guess it.")
    
    while guess_count < guess_limit:
        try:
            guess = int(input("\nEnter your guess: "))
            guess_count += 1
            
            if guess == secret_number:
                print("\nCongratulations! You won!")
                return
            elif guess < secret_number:
                print("Too low! Try a higher number.")
            else:
                print("Too high! Try a lower number.")
                
            print(f"Attempts remaining: {guess_limit - guess_count}")
            
        except ValueError:
            print("Please enter a valid number!")
            continue
    
    print(f"\nGame Over! The number was {secret_number}")

if __name__ == "__main__":
    play_number_guess() 
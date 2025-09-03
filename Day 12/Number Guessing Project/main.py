from art import logo
import random

play_again = True
EASY_DIFFICULTY_LIVES = 10
HARD_DIFFICULTY_LIVES = 5
SET_DIFFICULTY = True
num_lives = 0

def get_difficulty():
    difficulty = str(input("Choose a difficulty: Type 'easy' or 'hard': ")).lower()
    if difficulty == 'easy':
        return EASY_DIFFICULTY_LIVES
    elif difficulty == 'hard':
        return HARD_DIFFICULTY_LIVES
    else:
        print("Invalid option. Please try again.")
        return get_difficulty()


while play_again:
    print(logo)
    print("Welcome to the Number Guessing Game!")
    random_number = random.randint(1,101)
    print("I'm thinking of a number between 1 and 100.")
    num_lives = get_difficulty()
    game_over = False
    while not game_over:
        print(f"You have {num_lives} attempts remaining to guess the number.")
        current_guess = int(input("Make a guess: "))
        if current_guess > random_number:
            print("Too high.")
            num_lives -= 1
        elif current_guess < random_number:
            print("Too low.")
            num_lives -= 1
        else:
            print(f"You got it! The answer was {current_guess}.")
            game_over = True

        if num_lives == 0:
            print("You've run out of guesses. You lose.")
            print(f"The answer was: {random_number}")
            game_over = True
        elif current_guess != random_number:
            print("Guess again.")

    continue_playing = input("Would you like to play the Number Guessing Game again? Type 'y' for Yes or 'n' for No\n").lower()
    if continue_playing == 'n':
        play_again = False

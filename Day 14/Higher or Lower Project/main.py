from art import logo, vs
from game_data import data
import random
import os

correct_answer = True
score = 0
option_a = random.choice(data)
option_b = random.choice(data)

def format_data(account):
    account_name = account["name"]
    account_description = account["description"]
    account_country = account["country"]
    return f"{account_name}, {account_description}, from {account_country}"

def check_user_answer(a, b, choice):
    if a > b and choice == "A":
        return True
    elif b > a and choice == "B":
        return True
    elif choice != "A":
        if choice != "B":
            print("Invalid option. Please try again.")
            new_choice = str(input("Who has more followers? Type 'A' or 'B': ")).upper()
            return check_user_answer(follower_count_a, follower_count_b, new_choice)
    else:
        return False

while correct_answer:
    if option_b == option_a:
        while option_b == option_a:
            option_b = random.choice(data)

    print(f"Compare A : {format_data(option_a)}")

    print(vs)

    print(f"Against B : {format_data(option_b)}")

    follower_count_a = option_a["follower_count"]
    follower_count_b = option_b["follower_count"]

    user_choice = str(input("Who has more followers? Type 'A' or 'B': ")).upper()
    correct_answer = check_user_answer(follower_count_a, follower_count_b, user_choice)

    if not correct_answer:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(logo)
        print(f"Sorry, that's wrong. Final score: {score}")
    else:
        score += 1
        os.system('cls' if os.name == 'nt' else 'clear')
        print(logo)
        print(f"You're right! Current Score: {score}")
        option_a = option_b
        option_b = random.choice(data)

import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

def print_option(choice):
    match choice:
        case 0:
            print(rock)
        case 1:
            print(paper)
        case 2:
            print(scissors)
        case _:
            print("Invalid choice. Please try again.")

player_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper, or 2 for Scissors.\n"))

while player_choice > 2 or player_choice < 0:
    print("Invalid option. Please try again.")
    player_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper, or 2 for Scissors.\n"))

print_option(player_choice)

computer_choice = random.randint(0,2)
print(f"Computer chose: {computer_choice}")
print_option(computer_choice)

if player_choice == computer_choice:
    print("It's a draw.")
elif player_choice == 0:
    if computer_choice == 1:
        print("You lose. Computer wins.")
    else:
        print("Congratulations, you win!")
elif player_choice == 1:
    if computer_choice == 2:
        print("You lose. Computer wins.")
    else:
        print("Congratulations, you win!")
else:
    if computer_choice == 0:
        print("You lose. Computer wins.")
    else:
        print("Congratulations, you win!")

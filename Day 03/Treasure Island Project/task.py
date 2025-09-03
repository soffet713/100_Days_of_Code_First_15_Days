print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

def left_right(choice):
    match choice:
        case 'right':
            print("Oh no! You ran into a cave troll and they crushed you like a twig. Game Over.")
        case 'left':
            lake_choice = input("You have come to the edge of a lake. There is an island in the middle of the lake. You can either choose to wait for a boat or swim across. What will you do? Wait or Swim\n")
            swim_wait(lake_choice.lower())
        case _:
            print('Oh no! You fell into a massive hole onto a bed of spikes. Game Over.')

def swim_wait(choice):
    match choice:
        case 'swim':
            print("Ouch! You were attacked by a school of trout and drowned. Game Over.")
        case 'wait':
            door_color = input("You have reached the shores of the island unharmed and come to a mysterious building with three doors: a Red door, a Blue door, and a Yellow door. Which door would you like to go into? Red, Blue, or Yellow\n")
            door_choice(door_color.lower())
        case _:
            print("Invalid option - a viper bit you multiple times. There is no antidote. Game Over.")

def door_choice(choice):
    match choice:
        case 'red':
            print("You entered the red door. The door slammed shut behind you and you hear a loud rumbling. Suddenly there are sparks and flames engulf you, burning you alive. Game Over.")
        case 'blue':
            print("You entered the blue door. The door slams behind you. You hear heavy breathing and growling. Suddenly in the darkness, you see multiple pairs of eyes. Lights turned on and you are surrounded by 30 wild beasts. They attack. Game Over.")
        case 'yellow':
            print("You have chosen the yellow door. You win!")
        case _:
            print("Invalid option. A giant sea monster came out behind you and pulled you back into the water. Game Over.")

direction = input("You have come to a cross-road. Which direction do you want to go: left or right?\n")
left_right(direction.lower())

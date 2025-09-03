import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

total_characters = nr_letters + nr_symbols + nr_numbers

password_characters = []

for num_letter in range(0,nr_letters-1):
    password_characters.append(random.choice(letters))

for num_symbol in range(0,nr_symbols):
    password_characters.append(random.choice(symbols))

for num_number in range(0,nr_numbers):
    password_characters.append(random.choice(numbers))

random.shuffle(password_characters)

password = random.choice(letters)

for number in range(0,len(password_characters)):
    password += password_characters[number]

print(password)

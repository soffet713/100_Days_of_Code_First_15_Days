print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

def display_ticket_price(price):
    match price:
        case 5:
            print(f"Child tickets are ${price}.")
        case 7:
            print(f"Youth tickets are ${price}.")
        case 12:
            print(f"Adult tickets are ${price}.")
        case _:
            print("Invalid price option.")

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age?\n"))
    ticket_price = 12 if age >= 18 else (7 if (18>age>=12) else 5)
    bill += ticket_price
    display_ticket_price(ticket_price)
    wants_photo = input("Do you want to have a photo taken? Type Y for Yes or N for No\n")
    if wants_photo == 'Y':
        # Add $3 to bill total
        bill += 3

    print(f"Your final bill is: ${bill}")
else:
    print("Sorry you have to grow taller before you can ride.")

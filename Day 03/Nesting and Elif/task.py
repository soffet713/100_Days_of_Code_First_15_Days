print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

def display_ticket_price(price):
    match price:
        case 5:
            print(f"Child tickets are ${price}.")
        case 7:
            print(f"Child tickets are ${price}.")
        case 12:
            print(f"Child tickets are ${price}.")
        case _:
            print("Invalid price option.")

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age?\n"))
    ticket_price = 12 if age >= 18 else (7 if (18>age>=12) else 5)
    display_ticket_price(ticket_price)
    wants_photo = input("Do you want to have a photo taken? Type Y for Yes or N for No.")
else:
    print("Sorry you have to grow taller before you can ride.")

from menu import MENU
from resources import resources, coin_types, coins

enough_resources = True
turn_off_machine = False

def print_report():
    """Prints the report of the system including total remaining resources and the total amount of money/revenue made."""
    for resource in resources:
        if resource == "coffee":
            print(f"{resource}: {resources[resource]}g")
        else:
            print(f"{resource}: {resources[resource]}ml")
    total_money = sum_revenue()
    print(f"Money: ${total_money}")

def sum_revenue():
    """Calculates the revenue made based on the number of different coins in the machine."""
    total = 0
    i = 0
    for coin_type in coin_types:
        total += (coins[i][coin_type]["value"] * coins[i][coin_type]["quantity"])
        i += 1
    return round(total, 2)

def check_resources(drink_option):
    """Checks the amount of resources against the chosen beverage to see if there is enough available to make the drink."""
    check = True
    for resource in MENU[drink_option]["ingredients"]:
        if MENU[drink_option]["ingredients"][resource] > resources[resource]:
            print(f"There is not enough {resource}.")
            check = False
    return check

def check_currency(num_quarters, num_dimes, num_nickels, num_pennies, drink_option):
    """Checks the inserted coins and calculates the total amount against the cost of the chosen beverage to see if enough money has been provided for the purchase."""
    quarter_total = num_quarters * coins[0]["quarters"]["value"]
    dime_total = num_dimes * coins[1]["dimes"]["value"]
    nickel_total = num_nickels * coins[2]["nickels"]["value"]
    penny_total = num_pennies * coins[3]["pennies"]["value"]
    currency_total = quarter_total + dime_total + nickel_total + penny_total
    drink_cost = MENU[drink_option]["cost"]
    if currency_total >= drink_cost:
        change = round(currency_total - drink_cost, 2)
        add_currency(num_quarters, num_dimes, num_nickels, num_pennies)
        print(f"Here is ${change} in change.")
        deduct_change(change)
        print(f"Here is your {drink_option} ☕ Enjoy!")
        return True
    else:
        print("Sorry, that's not enough money. Money refunded.")
        return False

def deduct_change(change_amount):
    """Takes in the change amount and deducts the number of coins from the total number of coins held in the machine."""
    quarter_deduction = int(change_amount / coins[0]["quarters"]["value"])
    coins[0]["quarters"]["quantity"] -= quarter_deduction
    remaining_change = round(change_amount % coins[0]["quarters"]["value"],2)
    dime_deduction = int(remaining_change / coins[1]["dimes"]["value"])
    coins[1]["dimes"]["quantity"] -= dime_deduction
    remaining_change = round(change_amount % coins[1]["dimes"]["value"],2)
    nickel_deduction = int(remaining_change / coins[2]["nickels"]["value"])
    coins[2]["nickels"]["quantity"] -= nickel_deduction
    remaining_change = round(change_amount % coins[2]["nickels"]["value"],2)
    penny_deduction = remaining_change * 100
    coins[3]["pennies"]["quantity"] -= penny_deduction

def add_currency(num_quarters, num_dimes, num_nickels, num_pennies):
    """Adds inserted coins to total coins held within machine."""
    coins[0]["quarters"]["quantity"] += num_quarters
    coins[1]["dimes"]["quantity"] += num_dimes
    coins[2]["nickels"]["quantity"] += num_nickels
    coins[3]["pennies"]["quantity"] += num_pennies

def get_num_coins(coin):
    """Asks user for number of each type of coin and verifies users enter an integer."""
    try:
        user_input = int(input(f"How many {coin}? : "))
        return user_input
    except TypeError:
        print("Invalid input. Please try again.")
        return get_num_coins(coin)

def refill_resources(resource):
    """Allows user to maintain the coffee machine and refill resources."""
    if resource == 'water':
        resources[resource] = 300
    elif resource == "milk":
        resources[resource] = 200
    elif resource == "coffee":
        resources[resource] = 100
    else:
        print("Invalid resource input. Please try again.")
        new_resource = input("Which resource would you like to refill? water/milk/coffee : ")
        return refill_resources(new_resource)

def get_choice():
    choice = str(input("What would you like? (espresso/latte/cappuccino): ")).lower()
    if choice == "espresso" or choice == "latte" or choice == "cappuccino" or choice == "report" or choice == "refill" or choice == "off":
        return choice
    else:
        print("Invalid choice. Please try again.")
        return get_choice()

def update_resources(drink):
    for ingredient in MENU[drink]["ingredients"]:
        resources[ingredient] -= MENU[drink]["ingredients"][ingredient]

def get_return_to_top():
    response = input("Return to top menu? y or n : ").lower()
    if response == 'y':
        return True
    elif response == 'n':
        return False
    else:
        print("Invalid option. Please enter 'y' for Yes or 'n' for No.").lower()
        return get_return_to_top()

while not turn_off_machine:
    drink_choice = get_choice()

    if drink_choice == "report":
        print_report()
    elif drink_choice == "refill":
        continue_refilling = True
        while continue_refilling:
            resource_to_refill = input("Which resource would you like to refill? water/milk/coffee : ")
            refill_resources(resource_to_refill)
            refill_choice = input("Would you like to refill another resource? Type 'y' for Yes or 'n' for No : ").lower()
            if refill_choice != 'y':
                continue_refilling = False
    elif drink_choice == "off":
        turn_off_machine = True
        break
    else:
        enough_resources = check_resources(drink_choice)

        print("Please insert coins.")
        current_order = {
            "num_quarters" : 0,
            "num_dimes" : 0,
            "num_nickels" : 0,
            "num_pennies" : 0
        }
        for coin in coin_types:
            match coin:
                case "quarters":
                    current_order["num_quarters"] = get_num_coins(coin)
                case "dimes":
                    current_order["num_dimes"] = get_num_coins(coin)
                case "nickels":
                    current_order["num_nickels"] = get_num_coins(coin)
                case "pennies":
                    current_order["num_pennies"] = get_num_coins(coin)
                case _:
                    print("Invalid coin type.")

        enough_money = check_currency(current_order["num_quarters"], current_order["num_dimes"], current_order["num_nickels"], current_order["num_pennies"], drink_choice)

        if enough_money:
            update_resources(drink_choice)

    return_to_top = get_return_to_top()
    if not return_to_top:
        turn_off_machine = True

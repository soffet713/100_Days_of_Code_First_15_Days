from art import logo
import os

# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

bids_dict = {}
continue_playing = True

def find_highest_bidder(bidding_dictionary):
    highest_bid = 0
    highest_bidder = ""
    for bidder in bidding_dictionary:
        print(f"Current name: {bidder}")
        print(f"Current bid: ${bidding_dictionary[bidder]}")
        if bidding_dictionary[bidder] > highest_bid:
            highest_bid = bidding_dictionary[bidder]
            highest_bidder = bidder
    print(f"The highest bidder was {highest_bidder} with a bid of ${highest_bid}.")

while continue_playing:
    clear_terminal()
    print(logo)
    name = input("What is your name?: ")
    bet = int(input("What's your bid?: $"))
    bids_dict[name] = bet
    keep_playing = input("Are there any other bidders? Type 'yes' or 'no'\n").lower()
    if keep_playing == 'no':
        continue_playing = False
        find_highest_bidder(bids_dict)


max_bidder = max(bids_dict, key=bids_dict.get)
print(f"The highest bidder is {max_bidder} with a bid of {bids_dict[max_bidder]}.")

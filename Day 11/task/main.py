import random
from art import logo
from playingcards import cards, deck
import os

dealt_cards = []

def calculate_hand(cards):
    score = 0
    for card in cards:
        if card[0] == "A" and score + deck[card][0] > 21:
            score += 1
        else:
            score += deck[card][0]
    return score

def deal_cards():
    card1 = random.choice(cards)
    card2 = random.choice(cards)
    if (card1 != card2) and (card1 not in dealt_cards) and (card2 not in dealt_cards):
        dealt_cards.append(card1)
        dealt_cards.append(card2)
        return [card1, card2]

def add_card(hand):
    new_card = random.choice(cards)
    if new_card not in dealt_cards:
        dealt_cards.append(new_card)
        hand.append(new_card)
        return hand
    else:
        add_card(hand)

def compare_scores(pScore, cScore):
    if pScore > cScore:
        print(f"You scored {pScore} and the computer scored {cScore}. You Win!")
    elif cScore > pScore:
        print(f"The computer scored {cScore} and you scored {pScore}. You Lose! :(")
    else:
        print(f"You both scored {pScore} and {cScore}. It's a draw.")

play_again = True
keep_playing = True
player_cards = deal_cards()
player_score = calculate_hand(player_cards)
computer_cards = deal_cards()
computer_score = calculate_hand(computer_cards)

def print_final_scores():
    print(f"Your final hand: {player_cards}, final score: {player_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")

while play_again:
    print(logo)
    while keep_playing:
        print(f"Your cards: {player_cards}, current score: {player_score}")
        print(f"Computer's first card: {computer_cards[0]}")
        if player_score <= 21:
            another_card = input("Type 'y' to get another card, type 'n' to pass: ").lower()
            if another_card == "y":
                player_cards = add_card(player_cards)
                player_score = calculate_hand(player_cards)
            else:
                keep_playing = False
        else:
            print_final_scores()
            keep_playing = False

    if player_score <= 21:
        computer_draws = True

        while computer_draws:
            if computer_score < 17:
                computer_cards = add_card(computer_cards)
                computer_score = calculate_hand(computer_cards)
            else:
                computer_draws = False

        print_final_scores()
        if computer_score <= 21:
            compare_scores(player_score, computer_score)
        else:
            print("The computer went over. You win!")
    else:
        print("You went over. You lose :(")

    again = input("Do you want to play a game of BlackJack? y or n\n").lower()

    if again == "y":
        os.system('cls' if os.name == 'nt' else 'clear')
        player_cards = deal_cards()
        player_score = calculate_hand(player_cards)
        computer_cards = deal_cards()
        computer_score = calculate_hand(computer_cards)
        dealt_cards = []
        play_again = True
        keep_playing = True
    else:
        play_again = False

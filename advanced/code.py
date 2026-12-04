import time
import random
from adafruit_circuitplayground.express import cpx

score = 0


def calculate_score(hand):
    total = 0
    aces = 0
    for card in hand:
        if card in ['J', 'Q', 'K']:
            total += 10
        elif card == 'A':
            aces += 1
            total += 11
        else:
            total += int(card)

    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    return total


while True:
    try:
        print("New Round")
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        deck = ranks * 4
        random.shuffle(deck)
        player_hand = []
        dealer_hand = []

        while True:
            if cpx.button_a:
                if not deck:
                    deck = ranks * 4
                    random.shuffle(deck)

                card = deck.pop()
                player_hand.append(card)
                player_total = calculate_score(player_hand)

                print(f"Player drew: {card}, Hand: {player_hand}, Total: {player_total}")
                time.sleep(0.4)

                if player_total == 21:
                    print("Exact 21! You win 2 points!")
                    score += 2
                    break
                elif player_total > 21:
                    print("Bust! You went over 21.")
                    break

            elif cpx.button_b:
                player_total = calculate_score(player_hand)
                print(f"Player stays at {player_total} with hand {player_hand}.")
                time.sleep(0.4)
                break

            time.sleep(0.1)

        player_total = calculate_score(player_hand)


        if player_total < 21:
            print("Dealer's turn")
            while calculate_score(dealer_hand) < 17:
                if not deck:
                    deck = ranks * 4
                    random.shuffle(deck)

                card = deck.pop()
                dealer_hand.append(card)
                dealer_total = calculate_score(dealer_hand)

                print(f"Dealer drew: {card}, Hand: {dealer_hand}, Total: {dealer_total}")
                time.sleep(0.5)

            dealer_total = calculate_score(dealer_hand)

            if dealer_total > 21:
                print("Dealer bust! You win 1 point!")
                score += 1
            elif player_total > dealer_total:
                print("You win! Higher total than dealer. +1 point!")
                score += 1
            elif player_total == dealer_total:
                print("It's a tie! 0 points.")
            else:
                print("Dealer wins! 0 points.")

        print(f"Current Ongoing Score: {score}")
        time.sleep(1.5)


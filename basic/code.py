import time
import random
from adafruit_circuitplayground.express import cpx

neopixel_brightness = 1
score = 0


def wait_for_press():
       while True:
        if cpx.button_a:
            while cpx.button_a:
                pass
            return 'a'
        elif cpx.button_b:
            while cpx.button_b:
                pass
            return 'b'
        time.sleep(0.01)


while True:
    print("New Round")
    player_total = 0
    dealer_total = 0


    while True:
        print("Press Button A to Hit, or Button B to Stay.")
        choice = wait_for_press()

        if choice == 'a':
            card = random.randint(1, 10)
            player_total += card
            print(f"Player drew: {card}, Total: {player_total}")

            if player_total == 21:
                print("Exact 21! You win 2 points!")
                score += 2
                break
            elif player_total > 21:
                print("You went over 21.")
                break

        elif choice == 'b':
            print(f"Player stays at {player_total}.")
            break


    if player_total < 21:
        print("Dealer's turn")
        while dealer_total < 17:
            card = random.randint(1, 10)
            dealer_total += card
            print(f"Dealer drew: {card}, Dealer Total: {dealer_total}")
            time.sleep(0.5)

        if dealer_total > 21:
            print("Dealer busted, You win 1 point")
            score += 1
        elif player_total > dealer_total:
            print("You win bc higher total than dealer, 1 point")
            score += 1
        elif player_total == dealer_total:
            print("Tie")
        else:
            print("Dealer Wins")

    print(f"Current Ongoing Score: {score}")
    time.sleep(1)
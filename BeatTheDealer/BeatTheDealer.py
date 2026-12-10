#BeatTheDealer

""" This program runs a dice version of blackjack. The user starts with $100 and will be given the option to choose the amount to bet, and after they roll, the user will get the option to roll or stay. If they go over 21, they lose; if they win, they get double the bet."""

import random

def roll_dice(x):
    r1 = random.randrange(1,7)
    r2 = random.randrange(1,7)
    print(f"{x} rolled: {r1} and {r2}")
    total_roll = r1 + r2
    return total_roll

def player_turn():
    roll = roll_dice('You')
    player_total = 0
    print(f"Your total: {roll}")
    i = input("Roll again or stay? (R/S):")
    i = i.upper()
    player_total += roll
    if i == 'R':
        while i == 'R':
            roll = roll_dice('You')
            player_total += roll
            print(f"Your total: {player_total}")
            if player_total > 21:
                break
            i = input("Roll again or stay? (R/S):")
            i = i.upper()
    return player_total

def dealer_turn():
    dealerRole = roll_dice('Dealer')
    dealerTotal = 0
    print(f"Dealer total: {dealerRole}")
    dealerTotal += dealerRole
    while dealerTotal < 17:
        dealerRole = roll_dice('Dealer')
        dealerTotal += dealerRole
        print(f"Dealer total: {dealerTotal}")
    return dealerTotal



total_roll = 0
b = 0
balance = 100

print("WELCOME TO BEAT THE DEALER!")
print(f"Starting balance: ${balance}")
print()
wager = int(input("Enter your wager:"))
if wager < 1 or wager > balance:
    while wager < 1 or wager > balance:
        print("Error: Invalid Wager")
        wager = int(input("Enter your wager:"))
print()
print("Your Turn!")
playerNum = player_turn()
print()
if playerNum > 21:
    print(f"BUST! You lose ${wager}")
    balance -= wager
else:
    dealerNum = dealer_turn()
    print()
    if dealerNum > 21:
        print(f"DEALER BUST! You won ${wager}")
        balance += wager
    elif playerNum > dealerNum:
        print(f"VICTORY! You won ${wager}")
        balance += wager
    elif playerNum == dealerNum:
        print("It's a tie!")
    elif playerNum < dealerNum:
        print(f"DEFEAT! You lose ${wager}")
        balance -= wager
print(f"Your balance: ${balance}")
print()
if balance >= 1:
    answer = input("Play another round? (Y/N):")
    answer = answer.upper()
    print()
    if answer == 'Y':
        while answer == 'Y':
            wager = int(input("Enter your wager:"))
            if wager < 1 or wager > balance:
                while wager < 1 or wager > balance:
                    print("Error: Invalid Wager")
                    wager = int(input("Enter your wager:"))
            print()
            print("Your Turn!")
            playerNum = player_turn()
            print()
            if playerNum > 21:
                print(f"BUST! You lose ${wager}")
                balance -= wager
            else:
                dealerNum = dealer_turn()
                print()
                if dealerNum > 21:
                    print(f"DEALER BUST! You won ${wager}")
                    balance += wager
                elif playerNum > dealerNum:
                    print(f"VICTORY! You won ${wager}")
                    balance += wager
                elif playerNum == dealerNum:
                    print("It's a tie!")
                elif playerNum < dealerNum:
                    print(f"DEFEAT! You lose ${wager}")
                    balance -= wager
            print(f"Your balance: ${balance}")
            print()
            if balance < 1:
                print("You're out of Money")
                print(f"GAME OVER\nFinal balance: ${balance}\nThanks for playing!")
            else:
                answer = input("Play another round? (Y/N):")
                print()
                answer = answer.upper()
                if answer == 'N':
                    print(f"GAME OVER\nFinal balance: ${balance}\nThanks for playing!")
    else: 
        print(f"GAME OVER\nFinal balance: ${balance}\nThanks for playing!")


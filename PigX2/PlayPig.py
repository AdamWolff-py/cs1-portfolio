#PlayPig.py

""" This program is the game Pig. A player rolls 2 dice and adds their total. You roll until you reach a total over 100. If you roll a 1 and 1, you lose."""


import random


def roll_2_dice():
    die1 = random.randrange(1,7)
    die2 = random.randrange(1,7)
    dieT = die1 + die2
    if dieT == 12:
        print(f"You rolled a {die1} and a {die2}. Double sixes! Points earned : 24")
        return 24
    else:
        print(f"You rolled a {die1} and a {die2} for a total of {die1 + die2}")
        return die1 + die2


def playerTurn():
    total = 0
    turn = []
    global order
    while order != 'STOP':
        if order == 'STOP':
            break
        dice_total = roll_2_dice()
        total += dice_total
        turn += [dice_total]
        print(f"Your total is {total}")
        if dice_total == 2:
            print("You lose!")
            print()
            return [1]
        elif total >= 100:
            print("You reached 100!")
            print()
            return turn
        else:
            order = input("Press ENTER to roll or type STOP: ").upper()
    return [1]
     
      
#main program
g = 0
players = []
score = []
lengths = []
print("Let's play pig!")
player_amount = int(input("How many players? "))
for counter in range(0, player_amount):
    name = input(f"Enter player {counter + 1} name: ").upper()
    players += [name]


for i in range(len(players)):
    print(f"{players[i]}, it's your turn!")
    order = input("Press ENTER to roll or type STOP: ").upper()
    
    if order != 'STOP':
        score += [playerTurn()]
    elif order == 'STOP':
        score += [[1]]


print("\n\n")
print("RESULTS:")


for i in range(len(players)):
    g = sum(score[i])
    if g == 1:
        print(f"{players[i]}: Did not win.")
    elif g >= 100:
        print(f"{players[i]}: {score[i]}")
        
        
for i in score:
    lengths.append(len(i))
    
    
for i in range(len(lengths)):
    if lengths[i] == 1:
        lengths[i] = 100


lowest_length = min(lengths)

for i in range(len(lengths)):
    if lengths[i] == lowest_length:
        min_index = i
        
        
winner = players[min_index]


if lowest_length != 100:
    print(f"The winner is {winner} in {lowest_length} rolls!")
    
    
elif lowest_length == 100:
    print("There are no winners.")       
        
        

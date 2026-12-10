#HonorsProgram.py
""" By ADAM WOLFF"""
""" This program will take the stats for two teams from the user, and then it will use the stats to make a point system and distribute points to the teams; it then will take the points and turn them into a win percentage and print it. """

def split(point, degree, scale, higherIsBetter):
    global team1_points, team2_points
    difference = team1[degree] - team2[degree]
    if higherIsBetter == False:
        difference = -difference    #if it's a bad stat to win, this will flip the results of the difference ((aka which one it sees as winning more points through the negative attribution system))
    share = difference / scale
    if share > 1:
        share = 1          #this is determining how the points are shared so they can't go over 1 or under -1 because that would cause there to be more points given or taken than are total(available) for the specific stat
    elif share < -1:     #these are necessary because if the share is over 1 then the distribution will break the point total
        share = -1
    team1_points += point * (1 + share) / 2      #these two lines make it so that the distribution works out. If the difference is negative, that means team 2 is greater, so share is also negative. This matters because the 1 - share makes it 1 + share when the negatives cancel. These two lines distribute the points to the 2 teams, and throught the negatives knows which is winning and which is losing.
    team2_points += point * (1 - share) / 2
    return team1_points, team2_points
    
def percentWin(totalTeamPoints, maxPoints):
    chanceOfWin = ((totalTeamPoints / maxPoints) * 100)
    return chanceOfWin

#list = [PPG, PAPG, FGP, TPP, R, T, FTP]

team1_points = 0
team2_points = 0

team1 = [0, 0, 0, 0, 0, 0, 0]
team2 = [0, 0, 0, 0, 0, 0, 0]

print("WELCOME TO THE BASKETBALL GAME PREDICTOR!")
print()
print("PLEASE ENTER THE STATS FOR TEAM 1 BELOW")
team1[0] = float(input("Enter team 1's points per game: "))
team1[1] = float(input("Enter team 1's points allowed per game: "))
team1[2] = float(input("Enter team 1's field goal percentage: "))
team1[3] = float(input("Enter team 1's three-point percentage: "))
team1[4] = float(input("Enter team 1's rebounds per game: "))
team1[5] = float(input("Enter team 1's turnovers per game: "))
team1[6] = float(input("Enter team 1's free-throw percentage: "))
print()
print("PLEASE ENTER THE STATS FOR TEAM 2 BELOW")
team2[0] = float(input("Enter team 2's points per game: "))
team2[1] = float(input("Enter team 2's points allowed per game: "))
team2[2] = float(input("Enter team 2's field goal percentage: "))
team2[3] = float(input("Enter team 2's three-point percentage: "))
team2[4] = float(input("Enter team 2's rebounds per game: "))
team2[5] = float(input("Enter team 2's turnovers per game: "))
team2[6] = float(input("Enter team 2's free-throw percentage: "))
print()

home = input("Which team is at home? Enter 1, 2, or 0 for a neutral court: ")
print()

if team1[0] < 0 or team1[1] < 0 or team1[2] < 0 or team1[3] < 0 or team1[4] < 0 or team1[5] < 0 or team1[6] < 0 or team2[0] < 0 or team2[1] < 0 or team2[2] < 0 or team2[3] < 0 or team2[4] < 0 or team2[5] < 0 or team2[6] < 0:
    print("Invalid Input: All Input Must Be Positive")
elif team1[2] > 100 or team1[3] > 100 or team1[6] > 100 or team2[2] > 100 or team2[3] > 100 or team2[6] > 100:
    print("Invalid Input: Percentages Cannot Be Greater Than 100")
elif home != '0' and home != '1' and home != '2':
    print("Invalid Input: Home Team Must Be 1, 2, or 0")
else:
    split(4, 0, 10, True) #PPG

    split(4, 1, 10, False) #PAPG, False because a lower points allowed is better

    split(4, 2, 5, True) #FGP
 
    split(3, 3, 5, True) #TPP

    split(4, 4, 5, True) #R
 
    split(3, 5, 3, False) #T, False because fewer turnovers is better
 
    split(2, 6, 10, True) #FTP
 
    if home == '1':
     team1_points += 2
    elif home == '2':
     team2_points += 2
    
    allPoints = team1_points + team2_points
    team1_WinOdds = percentWin(team1_points, allPoints)
    team2_WinOdds = percentWin(team2_points, allPoints)
    
    print(f"Team 1 has a {team1_WinOdds:.2f}% to win. Team 2 has a {team2_WinOdds:.2f}% to win.")
    print()
    if team1_WinOdds != team2_WinOdds:
        if team1_WinOdds > team2_WinOdds:
            print("The predicted winner is Team 1!")
        else:
            print("The predicted winner is Team 2!")
    else:
        print("The prediction is unclear: Equal chance of victory for both teams.")

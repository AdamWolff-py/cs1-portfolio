#NBAProspects

""" Determines the NBA prospects of the user based on their stats and position."""

print("Welcome to the NBA Draft Prospect Evaluator!")

position = input("Enter the player's position (guard, forward, or center):")

position = position.upper()

if position != "GUARD":
    if position != "FORWARD":
        if position != "CENTER":
            print("Invalid input.")

if position == "GUARD":
    ppg = float(input("Enter points per game:"))
    apg = float(input("Enter assists per game:"))
    tpp = float(input("Enter three-point percentage:"))
    
    if ppg >= 18:
        if apg >= 6:
            if tpp >= 38:
                print("SCOUTING RESULT: LOTTERY PICK")
                
    if ppg >= 18:
        if apg >= 6:
            if tpp < 38:
                print("SCOUTING RESULT: FIRST-ROUND PROSPECT")
                
    if ppg >= 18:
        if apg < 6:
            print("SCOUTING RESULT: SCORING SPECIALIST")
            
    if ppg < 18:
        if apg >= 7:
            print("SCOUTING RESULT: PASS-FIRST PROSPECT")
            
    if ppg < 18:
        if apg < 7:
            print("SCOUTING RESULT: NEEDS MORE DEVELOPMENT")
            
if position == "FORWARD":
    ppg = float(input("Enter points per game:"))
    rpg = float(input("Enter rebounds per game:"))
    fgp = float(input("Enter Field-goal percentage:"))
    
    if ppg >= 15:
        if rpg >= 7:
            if fgp >= 50:
                print("SCOUTING RESULT: LOTTERY PICK")
                
    if ppg >= 15:
        if rpg >= 7:
            if fgp < 50:
                print("SCOUTING RESULT: FIRST-ROUND PROSPECT")
                
    if ppg >= 15:
        if rpg < 7:
            print("SCOUTING RESULT: OFFENSIVE SPECIALIST")
            
    if ppg < 15:
        if rpg >= 9:
            print("SCOUTING RESULT: DEFENSIVE/REBOUNDING PROSPECT")
            
    if ppg < 15:
        if rpg < 9:
            print("SCOUTING RESULT: NEEDS MORE DEVELOPMENT")
            
if position == "CENTER":
    rpg = float(input("Enter rebounds per game:"))
    bpg = float(input("Enter blocks per game:"))
    fgp = float(input("Enter field-goal percentage:"))
    
    if rpg >= 10:
        if bpg >= 2:
            if fgp >= 55:
                print("SCOUTING RESULT: LOTTERY PICK")
                
    if rpg >= 10:
        if bpg >= 2:
            if fgp < 55:
                print("SCOUTING RESULT: FIRST-ROUND PROSPECT")
                
    if rpg >= 10:
        if bpg < 2:
            print("SCOUTING RESULT: STRONG REBOUNDING PROSPECT")
            
    if rpg < 10:
        if bpg >= 2.5:
            print("SCOUTING RESULT: DEFENSIVE SPECIALIST")
            
    if rpg < 10:
        if bpg < 2.5:
            print("SCOUTING RESULT: NEEDS MORE DEVELOPMENT")

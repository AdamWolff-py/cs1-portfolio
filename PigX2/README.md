# Pig Dice Game

## Description
This program is a text-based version of the dice game Pig for one or more players. Each player takes a turn rolling two dice and adding them to a running total, trying to reach 100 points in as few rolls as possible. After each roll, the player chooses to roll again or type STOP. Double sixes are a bonus worth 24 points, and rolling snake eyes (1 and 1) ends the turn with a loss. When every player has had a turn, the program prints the results and names the winner: the player who reached 100 in the fewest rolls.

## Skills Practiced
- Writing and calling functions that return values
- Using `while` and `for` loops
- Generating random numbers with the `random` module
- Storing and processing data in lists, including lists of lists
- Handling user input and making decisions with `if` / `elif` / `else`
- Finding the smallest value in a list and tracking its position

## What I Learned
- How to break a program into functions that each do one job
- How to use a list to record every roll in a turn, not just the final total
- How to use a special value to track whether a player lost or stopped early
- How a `global` variable shares information between a function and the main program

## Future Improvements
- Let players take multiple rounds, like traditional Pig
- Handle ties when two players reach 100 in the same number of rolls
- Replace the `global` variable with function parameters and return values
- Check user input so entering something other than a number doesn't crash the program

## Author
Created by Adam Wolff as part of Computer Science 1 coursework.

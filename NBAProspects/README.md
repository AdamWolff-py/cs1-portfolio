# NBA Draft Prospect Evaluator

## Description
This program evaluates a basketball player's NBA draft prospects based on their position and stats. The user enters a position (guard, forward, or center), and the program asks for the three stats that matter most for that position. Guards are rated on points, assists, and three-point percentage. Forwards are rated on points, rebounds, and field-goal percentage. Centers are rated on rebounds, blocks, and field-goal percentage. The program compares the stats against set benchmarks and prints a scouting result, such as Lottery Pick, First-Round Prospect, a specialist rating, or Needs More Development. Enter percentages as whole numbers (for example, 38 for 38%).

## Skills Practiced
- Using nested `if` statements to make decisions
- Converting user input to floats for comparisons
- Using string methods like `.upper()` so input isn't case-sensitive
- Checking user input for invalid entries
- Organizing a program into separate branches for different cases

## What I Learned
- How to use nested conditions to sort input into different categories
- How to make input case-insensitive so "guard," "Guard," and "GUARD" all work
- How to set up benchmarks and compare values against them
- How to structure a program so each position asks for only the stats it needs

## Future Improvements
- Use `elif` and `and` to make the decision logic shorter and easier to read
- Ask again when the position is invalid instead of ending the program
- Handle non-number stat entries so the program doesn't crash
- Let the user evaluate multiple players without restarting
- Put each position's evaluation in its own function

## Author
Created by Adam Wolff as part of Computer Science 1 coursework.

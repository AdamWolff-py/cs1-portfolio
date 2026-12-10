# Basketball Game Predictor

## Description
This program predicts the winner of a basketball game between two teams. The user enters seven stats for each team and says which team is at home, or 0 for a neutral court. The program checks that every stat is positive and that no percentage is over 100. It then splits points between the two teams stat by stat and turns each team's share of the total into a win percentage.

For each stat, the team with the better number gets a bigger share of that stat's points. The bigger the gap, the bigger the share. Once the gap reaches the stat's full-share gap, the better team gets all of that stat's points. Equal stats split the points evenly. For points allowed and turnovers, lower numbers are better.

| Stat | Points | Gap for full share | Better when |
|------|--------|--------------------|-------------|
| Points per game | 4 | 10 | Higher |
| Points allowed per game | 4 | 10 | Lower |
| Field goal % | 4 | 5 | Higher |
| Three-point % | 3 | 5 | Higher |
| Rebounds per game | 4 | 5 | Higher |
| Turnovers per game | 3 | 3 | Lower |
| Free-throw % | 2 | 10 | Higher |
| Home court | 2 | — | — |

Each team's win chance is its points divided by all the points given out. The program prints both percentages and the predicted winner.

## Skills Practiced
- Designing a weighted scoring system
- Writing a reusable function with parameters that control its behavior
- Storing each team's stats in a list and accessing them by index
- Validating input with compound conditions using `and` / `or`
- Limiting values to a range so the math stays correct
- Formatting output with f-strings (`:.2f`)

## What I Learned
- How to turn real-world stats into a fair point system
- How to write one function that handles every stat by passing in its weight, scale, and direction
- How flipping the sign of a difference handles stats where lower is better
- How capping a value keeps the point totals from breaking
- How to turn a share of points into a percentage

## Future Improvements
- Check each stat as it's entered instead of after everything is typed in
- Pass the team scores in and out of the function instead of using `global`
- Use loops to collect the stats instead of 14 separate input lines
- Test the weights against real game results and adjust them
- Let the user compare more than two teams or run several matchups

## Author
Created by Adam Wolff as part of the Computer Science 1 honors program.

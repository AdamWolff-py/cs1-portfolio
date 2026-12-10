# Beat the Dealer

## Description
This program is a dice version of blackjack. The player starts with $100 and picks how much to bet each round. On their turn, the player rolls two dice and chooses to roll again or stay, trying to get as close to 21 as possible without going over. If the player goes over 21, they bust and lose the bet. If not, the dealer rolls and must keep rolling until reaching at least 17. The player wins the amount of their bet if the dealer busts or the player's total is higher. If the dealer's total is higher, the player loses the bet. A tie returns the bet. The game continues round after round until the player chooses to quit or runs out of money.

## Skills Practiced
- Writing functions with parameters and return values
- Using `while` loops for repeated turns and rounds
- Generating random numbers with the `random` module
- Validating user input so bets stay within the player's balance
- Using `if` / `elif` / `else` to decide the outcome of each round
- Tracking a running balance across multiple rounds

## What I Learned
- How to reuse one function for both the player and the dealer by passing in a name
- How to write a computer-controlled turn that follows a fixed rule (the dealer hits until 17)
- How to use a loop to keep asking until the user enters a valid bet
- How to keep a game going across rounds while tracking money won and lost

## Future Improvements
- Put the code for one round into a function so it isn't repeated
- Handle non-number bets so the program doesn't crash
- Show a "Game Over" message when the player runs out of money in the first round
- Ask again when the player types something other than R/S or Y/N
- Track stats like rounds played, wins, and losses

## Author
Created by Adam Wolff as part of Computer Science 1 coursework.

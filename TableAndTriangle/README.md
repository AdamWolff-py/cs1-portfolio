# Table and Triangle

## Description
This program asks the user for a number of rows and a number of columns, then draws two shapes out of asterisks. First, it prints a rectangle with the given number of rows and columns. Then it prints an upside-down triangle with the same number of rows: the first row has as many stars as there are rows, and each row after that has one fewer, down to a single star. Both numbers must be between 1 and 80. If either number is out of range, the program prints an error message and doesn't draw the shapes.

## Skills Practiced
- Using nested `for` loops to print rows and columns
- Using a `while` loop that counts down
- Printing on the same line with `print(end="")`
- Converting user input to integers
- Checking that input falls within a valid range

## What I Learned
- How nested loops work together, with the outer loop handling rows and the inner loop handling columns
- How to change the length of each row to build a triangle shape
- How to use `end=""` to control where a new line starts
- How to give the user a clear error message for each kind of invalid input

## Future Improvements
- Check the input once and store the result instead of repeating the same nested `if` statements
- Use `and` to combine conditions so the code is shorter and easier to read
- Ask again when the user enters an invalid number instead of ending the program
- Handle non-number entries so the program doesn't crash
- Add options for other shapes, like a right-side-up triangle or a hollow rectangle

## Author
Created by Adam Wolff as part of Computer Science 1 coursework.

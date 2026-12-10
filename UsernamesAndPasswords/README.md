# Usernames and Passwords

## Description
This program simulates a login screen for a website. It reads a list of usernames and passwords from a text file, then asks the user for a username. If the username isn't on the list, the program says it wasn't found. If it is, the program asks for the password and checks that it matches that username. It prints "Login successful." for a correct match and "Invalid password" otherwise.

The program needs a file named `usernamesAndPasswords-2.text` in the same folder. Each line holds one username and its password, separated by a space:

    jsmith pass123
    mjones hello456

## Skills Practiced
- Reading data from a text file with `with open()`
- Splitting each line into separate values with `.split()`
- Storing related data in parallel lists
- Checking whether a value is in a list with `in`
- Finding a value's position with `.index()`

## What I Learned
- How to load data from a file into a program
- How parallel lists keep related data lined up by position
- How to check that a username and password belong together by comparing their positions
- How to give the user a different message for each kind of failed login

## Future Improvements
- Look up the password at the username's position instead of searching the whole password list, so two users can share a password
- Give the user a few tries before locking them out
- Use a dictionary to match each username to its password
- Store passwords securely (hashed) instead of as plain text
- Handle a missing or badly formatted data file without crashing

## Author
Created by Adam Wolff as part of Computer Science 1 coursework.

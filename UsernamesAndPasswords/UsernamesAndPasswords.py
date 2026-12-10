#UsernameAndPassword

""" This program takes the data from a text file and then checks the user's username and password to log in to the "website"."""

usernames_list = []
passwords_list = []

with open("usernamesAndPasswords-2.text", mode = "r") as usernameAndPassword:
    for record in usernameAndPassword:
        username, password = record.split()
        usernames_list += [username]
        passwords_list += [password]
        
UserI = input("Username: ")

if UserI in usernames_list:
    PassI = input("Password: ")
    if PassI in passwords_list:
        x = usernames_list.index(UserI)
        y = passwords_list.index(PassI)
        if x == y:
            print("Login successful.")
        elif x != y:
            print("Invalid password")
    elif PassI not in passwords_list:
        print("Invalid password")
        
elif UserI not in usernames_list:
    print(f"{UserI} is not found.")

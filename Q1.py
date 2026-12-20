# Question 1: Username Validation System
# Rules:
#   1. At least 5 characters long.
#   2. Must not contain only spaces.
#   3. Must not equal "admin", ignoring case.

username = input("Enter a username: ")

if username.strip() == "":
    # A username made only of spaces (or empty) is rejected first,
    # because it also fails the length rule.
    print("Invalid username: the username must not contain only spaces.")
elif len(username) < 5:
    print("Invalid username: the username must contain at least 5 characters.")
elif username.lower() == "admin":
    print('Invalid username: the username must not be "admin".')
else:
    print("Valid username:", username)

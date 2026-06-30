# users.py

# This dictionary will store all users
# For now, data disappears when we close the program
# Later we will replace it with JSON and database

users = {}


# Function to create a new user
def register_user(username, email, password):

    # Check if email already exists
    if email in users:
        return False, "Email already exists!"

    # Create new user
    users[email] = {
        "username": username,
        "password": password
    }

    return True, "Account created successfully!"


# Function to login a user
def login_user(email, password):

    # Check if email exists
    if email not in users:
        return False, "User not found!"

    # Check password
    if users[email]["password"] != password:
        return False, "Wrong password!"

    return True, f"Welcome {users[email]['username']}!"


# Function to display users
# This is only for practice/debugging
def show_users():

    for email, data in users.items():
        print(email, data)
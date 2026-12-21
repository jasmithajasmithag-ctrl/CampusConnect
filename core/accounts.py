# Student Account Management

import bcrypt

users = {}


# Student Registration
def register_user(username, password):

    if username in users:
        return "Username already exists!"

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    users[username] = hashed_password

    return "Registration successful!"


# Student Login
def login_user(username, password):

    if username not in users:
        return "User not found!"

    stored_password = users[username]

    if bcrypt.checkpw(password.encode("utf-8"), stored_password):
        return "Login successful!"

    return "Incorrect password!"
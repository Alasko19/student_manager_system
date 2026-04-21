def register(users):
    username = input("Enter username: ")
    if username in users:
        print("username alreday exists!")
        return users

    password = input("Enter password: ")
    users[username] = password
    print("registration successful!")
    return users

def login(users):
    username = input("username: ")
    password = input("password: ")
    if username in users and users[username] == password:
        print("login successful!")
        return username
    print("invalid login!")
    return None
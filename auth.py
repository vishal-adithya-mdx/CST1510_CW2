import os
import bcrypt
from pathlib import Path
import tempfile

filepath = "Data/users.txt"
# print(filepath.exists())

def user_exists(username, path=filepath):
    """Return True if username already has a record in the store."""
    if not os.path.exists(path):
        return False
    with open(path) as f:
        for line in f:
            stored_username, _ = line.strip().split(",", 1)
            if stored_username.lower() == username.lower():
                return True
    return False


def special_char_exists(password):
    """Checks if the given password contains atleast one special charecters."""
    chars = [i for i in password]
    spl_chars = "!@#$%&^*)(}{][:;<>/?"

    for char in chars:
        if char in spl_chars:
            return True
    else:
        return False
special_char_exists("mdx@123")


def digit_exists(password):
    """Checks if the given password contains atleast one digit."""
    chars = [i for i in password]
    for char in chars:
        if char.isdigit():
            return True
    else:
        return False

    
def register_user(username, password, path=filepath):
    """Hash password and append username,hash to the store."""

    hashed = bcrypt.hashpw(password.encode("utf-8"), 
                           bcrypt.gensalt())
    
    if user_exists(username,path):
        return (False,"User Name already exists")
    elif len(password) < 8:
        return (False,"Password must be at least 8 characters")
    elif special_char_exists(password) != True:
        return (False, "Pasword must have atleast one special character.")
    elif digit_exists(password) != True:
        return (False, "Password must have atleast one numeric character.")
    
    else:
        with open(path, "a") as f:
            f.write(f"{username},{hashed.decode('utf-8')}\n")
            return (True,"User Registration Complete")

def login_user(username, password, path=filepath):
    """Return True if username/password match a stored, hashed record."""
    with open(path) as f:
        for line in f:
            stored_username, stored_hash = line.strip().split(",", 1)
            if stored_username.lower() == username.lower():
                return bcrypt.checkpw(password.encode("utf-8"), stored_hash.encode("utf-8"))
    return False


def login_user_safe(username, password, path=filepath):
    """Return False, not a crash, if the store does not exist yet."""
    if not os.path.exists(path):
        return (False,"File path does not exists.")
    elif login_user(username, password, path):
        return (login_user(username, password, path),"Login Sucess!")
    else:
        return (login_user(username,password,path),"Incorrect Password!")

def main():
    """A menu to try it out."""
    while True:
        print("\n1. Register\n2. Log in\n3. Exit")
        choice = input("> ")
        if choice == "3":
            print("Goodbye!")
            break
        if choice in ("1", "2"):
            name = input("Username: ")
            password = input("Password: ")
            if choice == "1":
                ok, message = register_user(name, password)
            else:
                ok, message = login_user_safe(name, password)
            print(("OK: " if ok else "NO: ") + message)

if __name__ == "__main__":
    main()
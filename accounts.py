import json
import os
import hashlib

ACCOUNT_FILE = "accounts.json"


def hash_password(password):
    """Convert the password into a secure hash."""
    return hashlib.sha256(password.encode()).hexdigest()


def load_accounts():
    """Load all saved accounts."""

    if not os.path.exists(ACCOUNT_FILE):
        return {}

    with open(ACCOUNT_FILE, "r") as file:
        return json.load(file)


def save_account(username, email, password):
    """Save a new account."""

    accounts = load_accounts()

    accounts[username] = {
        "email": email,
        "password": hash_password(password)
    }

    with open(ACCOUNT_FILE, "w") as file:
        json.dump(accounts, file, indent=4)


def check_login(username, password):
    """Check whether the username and password are correct."""

    accounts = load_accounts()

    if username not in accounts:
        return False

    hashed_password = hash_password(password)

    return accounts[username]["password"] == hashed_password
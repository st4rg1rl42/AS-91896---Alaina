import json
import os
import hashlib


ACCOUNT_FILE = "accounts.json"


# -------------------- Password --------------------

def hash_password(password):
    """Convert the password into a secure hash."""

    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# -------------------- Accounts --------------------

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


# -------------------- Current User --------------------

current_user = None


def set_current_user(username):
    """Remember which user is currently logged in."""

    global current_user

    current_user = username


def get_current_user():
    """Return the username of the currently logged-in user."""

    return current_user


def logout_user():
    """Forget the currently logged-in user."""

    global current_user

    current_user = None


# -------------------- Discussions --------------------

POST_FILE = "posts.json"


def load_posts():
    """Load all discussion posts."""

    if not os.path.exists(POST_FILE):
        return []

    with open(POST_FILE, "r") as file:
        return json.load(file)


def save_posts(posts):
    """Save all discussion posts."""

    with open(POST_FILE, "w") as file:
        json.dump(posts, file, indent=4)


def create_post(text):
    """Create and save a new discussion post."""

    posts = load_posts()

    username = get_current_user()

    new_post = {
        "id": len(posts) + 1,
        "username": username,
        "text": text,
        "likes": 0,
        "replies": []
    }

    posts.append(new_post)

    save_posts(posts)


def add_reply(post_id, text):
    """Add a reply to an existing post."""

    posts = load_posts()

    username = get_current_user()

    for post in posts:

        if post["id"] == post_id:

            reply = {
                "username": username,
                "text": text
            }

            post["replies"].append(reply)

            break

    save_posts(posts)
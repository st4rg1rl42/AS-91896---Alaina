"""
Author: Laaibah Ghelani
Date: 14th August, 2026
Purpose: Account management functions for Alaina.
"""

import json
import os
import hashlib


# -------------------- Files --------------------

ACCOUNT_FILE = "accounts.json"
POST_FILE = "posts.json"


# ============================================================
# PASSWORD
# ============================================================

def hash_password(password):
    """Convert the password into a secure hash."""

    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# ============================================================
# ACCOUNTS
# ============================================================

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
        json.dump(
            accounts,
            file,
            indent=4
        )


def check_login(username, password):
    """Check whether the username and password are correct."""

    accounts = load_accounts()

    if username not in accounts:
        return False

    hashed_password = hash_password(password)

    return accounts[username]["password"] == hashed_password


# ============================================================
# CURRENT USER
# ============================================================

current_user = None


def set_current_user(username):
    """Remember the user who is currently logged in."""

    global current_user

    current_user = username


def get_current_user():
    """Return the username of the currently logged-in user."""

    return current_user


def logout_user():
    """Log out the current user."""

    global current_user

    current_user = None


# ============================================================
# POSTS
# ============================================================

def load_posts():
    """Load all saved discussion posts."""

    if not os.path.exists(POST_FILE):
        return []

    with open(POST_FILE, "r") as file:
        return json.load(file)


def save_posts(posts):
    """Save all discussion posts."""

    with open(POST_FILE, "w") as file:
        json.dump(
            posts,
            file,
            indent=4
        )


def create_post(text, subject=None):
    """Create and save a new post."""

    posts = load_posts()

    username = get_current_user()

    if username is None:
        return False


    # Give the new post a unique ID

    if posts:

        new_id = max(
            post["id"]
            for post in posts
        ) + 1

    else:

        new_id = 1


    new_post = {
        "id": new_id,
        "username": username,
        "text": text,
        "subject": subject,
        "likes": [],
        "replies": []
    }


    posts.append(new_post)

    save_posts(posts)

    return True


def add_reply(post_id, text):
    """Save a reply to a post."""

    posts = load_posts()

    username = get_current_user()

    if username is None:
        return False


    for post in posts:

        if post["id"] == post_id:

            reply = {
                "username": username,
                "text": text
            }

            post["replies"].append(reply)

            save_posts(posts)

            return True


    return False


# ============================================================
# LIKES
# ============================================================

def toggle_like(post_id):
    """Like or unlike a post."""

    posts = load_posts()

    username = get_current_user()

    if username is None:
        return False


    for post in posts:

        if post["id"] == post_id:

            if username in post["likes"]:

                post["likes"].remove(username)

            else:

                post["likes"].append(username)


            save_posts(posts)

            return True


    return False


# ============================================================
# DELETE
# ============================================================

def delete_post(post_id):
    """Delete a post if the current user created it."""

    posts = load_posts()

    username = get_current_user()

    if username is None:
        return False


    for post in posts:

        if post["id"] == post_id:

            # Only the creator can delete the post

            if post["username"] != username:
                return False


            posts.remove(post)

            save_posts(posts)

            return True


    return False
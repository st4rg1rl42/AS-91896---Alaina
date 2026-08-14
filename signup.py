"""
Author: Laaibah Ghelani
Date: 14th August, 2026
Purpose: Sign-up page for Alaina.
This file sets up the sign-up window, handles user input, and creates new accounts.
"""

from accounts import save_account, load_accounts
import customtkinter as ctk
from PIL import Image
import re


# -------------------- Colours --------------------

purple = "#6C4AB6"
light_purple = "#9D8DF1"
bg = "#D6C3FC"
dark_purple = "#33244A"
fg = "#EAE0FD"
input_bg = "#FBF9FF"
border_purple = "#B9A8E8"
red = "#D9534F"


# -------------------- Window Setup --------------------

ctk.set_appearance_mode("light")

window = ctk.CTk()
window.title("Alaina")
window.geometry("900x600")
window.minsize(500, 600)
window.configure(fg_color=bg)


# -------------------- Load Icons --------------------

user_icon = ctk.CTkImage(
    light_image=Image.open("user.png"),
    size=(20, 20)
)

lock_icon = ctk.CTkImage(
    light_image=Image.open("lock.png"),
    size=(20, 20)
)

eye_icon = ctk.CTkImage(
    light_image=Image.open("eye.png"),
    size=(20, 20)
)

eye_off_icon = ctk.CTkImage(
    light_image=Image.open("eye_off.png"),
    size=(20, 20)
)


# -------------------- Functions --------------------

def valid_email(email):
    """Check whether the email has a valid format."""

    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    return re.match(
        pattern,
        email
    ) is not None


def open_login():
    """Open the login page."""

    window.destroy()

    import login


def toggle_password():
    """Show or hide the password."""

    if password_entry.cget("show") == "*":

        password_entry.configure(
            show=""
        )

        password_eye_button.configure(
            image=eye_icon
        )

    else:

        password_entry.configure(
            show="*"
        )

        password_eye_button.configure(
            image=eye_off_icon
        )


def toggle_confirm_password():
    """Show or hide the confirm password."""

    if confirm_password_entry.cget("show") == "*":

        confirm_password_entry.configure(
            show=""
        )

        confirm_eye_button.configure(
            image=eye_icon
        )

    else:

        confirm_password_entry.configure(
            show="*"
        )

        confirm_eye_button.configure(
            image=eye_off_icon
        )


def signup():
    """Check that all sign-up fields are valid and create an account."""

    username = username_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get()
    confirm_password = confirm_password_entry.get()

    accounts = load_accounts()

    if (
        not username
        or not email
        or not password
        or not confirm_password
    ):

        message_label.configure(
            text="Please fill in all fields.",
            text_color=red
        )

    elif username in accounts:

        message_label.configure(
            text="That username is already taken.",
            text_color=red
        )

    elif not valid_email(email):

        message_label.configure(
            text="Please enter a valid email address.",
            text_color=red
        )

    elif len(password) < 5:

        message_label.configure(
            text="Password must be at least 5 characters.",
            text_color=red
        )

    elif password != confirm_password:

        message_label.configure(
            text="Passwords do not match.",
            text_color=red
        )

    else:

        save_account(
            username,
            email,
            password
        )

        message_label.configure(
            text="Account created! You can now log in.",
            text_color=purple
        )


# -------------------- Main Card --------------------

signup_card = ctk.CTkFrame(
    window,
    width=430,
    height=520,
    corner_radius=32,
    fg_color=fg,
    border_width=1,
    border_color="#EEE8FA"
)

signup_card.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
)

signup_card.pack_propagate(False)


# -------------------- Title --------------------

title_label = ctk.CTkLabel(
    signup_card,
    text="Create Account 💜",
    font=("Segoe UI", 32, "bold"),
    text_color=purple
)

title_label.pack(
    pady=(30, 0)
)


# -------------------- Subtitle --------------------

subtitle_label = ctk.CTkLabel(
    signup_card,
    text="Create your account to get started!",
    font=("Segoe UI", 14, "bold"),
    text_color=dark_purple
)

subtitle_label.pack(
    pady=(0, 20)
)


# -------------------- Username --------------------

username_frame = ctk.CTkFrame(
    signup_card,
    width=340,
    height=52,
    corner_radius=14,
    fg_color="#FBF9FF",
    border_width=2,
    border_color="#B9A8E8"
)

username_frame.pack(
    pady=5
)

username_frame.pack_propagate(False)


username_icon = ctk.CTkLabel(
    username_frame,
    text="",
    image=user_icon,
    fg_color="transparent"
)

username_icon.pack(
    side="left",
    padx=(16, 7)
)


username_entry = ctk.CTkEntry(
    username_frame,
    width=285,
    height=44,
    border_width=0,
    fg_color="transparent",
    text_color=dark_purple,
    placeholder_text="Username",
    placeholder_text_color="#A9A0B8",
    font=("Segoe UI", 13)
)

username_entry.pack(
    side="left"
)


# -------------------- Email --------------------

email_frame = ctk.CTkFrame(
    signup_card,
    width=340,
    height=52,
    corner_radius=14,
    fg_color="#FBF9FF",
    border_width=2,
    border_color="#B9A8E8"
)

email_frame.pack(
    pady=5
)

email_frame.pack_propagate(False)


email_icon = ctk.CTkLabel(
    email_frame,
    text="✉",
    font=("Segoe UI", 19),
    text_color=purple,
    fg_color="transparent"
)

email_icon.pack(
    side="left",
    padx=(16, 7)
)


email_entry = ctk.CTkEntry(
    email_frame,
    width=285,
    height=44,
    border_width=0,
    fg_color="transparent",
    text_color=dark_purple,
    placeholder_text="Email",
    placeholder_text_color="#A9A0B8",
    font=("Segoe UI", 13)
)

email_entry.pack(
    side="left"
)


# -------------------- Password --------------------

password_frame = ctk.CTkFrame(
    signup_card,
    width=340,
    height=52,
    corner_radius=14,
    fg_color="#FBF9FF",
    border_width=2,
    border_color="#B9A8E8"
)

password_frame.pack(
    pady=5
)

password_frame.pack_propagate(False)


password_icon = ctk.CTkLabel(
    password_frame,
    text="",
    image=lock_icon,
    fg_color="transparent"
)

password_icon.pack(
    side="left",
    padx=(16, 7)
)


password_entry = ctk.CTkEntry(
    password_frame,
    width=235,
    height=44,
    border_width=0,
    fg_color="transparent",
    text_color=dark_purple,
    placeholder_text="Password",
    placeholder_text_color="#A9A0B8",
    show="*",
    font=("Segoe UI", 13)
)

password_entry.pack(
    side="left"
)


password_eye_button = ctk.CTkButton(
    password_frame,
    text="",
    image=eye_off_icon,
    width=35,
    height=35,
    fg_color="transparent",
    hover_color="#EDE6FF",
    command=toggle_password
)

password_eye_button.pack(
    side="right",
    padx=10
)


# -------------------- Confirm Password --------------------

confirm_password_frame = ctk.CTkFrame(
    signup_card,
    width=340,
    height=52,
    corner_radius=14,
    fg_color="#FBF9FF",
    border_width=2,
    border_color="#B9A8E8"
)

confirm_password_frame.pack(
    pady=5
)

confirm_password_frame.pack_propagate(False)


confirm_password_icon = ctk.CTkLabel(
    confirm_password_frame,
    text="",
    image=lock_icon,
    fg_color="transparent"
)

confirm_password_icon.pack(
    side="left",
    padx=(16, 7)
)


confirm_password_entry = ctk.CTkEntry(
    confirm_password_frame,
    width=235,
    height=44,
    border_width=0,
    fg_color="transparent",
    text_color=dark_purple,
    placeholder_text="Confirm Password",
    placeholder_text_color="#A9A0B8",
    show="*",
    font=("Segoe UI", 13)
)

confirm_password_entry.pack(
    side="left"
)


confirm_eye_button = ctk.CTkButton(
    confirm_password_frame,
    text="",
    image=eye_off_icon,
    width=35,
    height=35,
    fg_color="transparent",
    hover_color="#EDE6FF",
    command=toggle_confirm_password
)

confirm_eye_button.pack(
    side="right",
    padx=10
)


# -------------------- Message --------------------

message_label = ctk.CTkLabel(
    signup_card,
    text="",
    font=("Segoe UI", 14),
    text_color=red
)

message_label.pack(
    pady=(7, 2)
)


# -------------------- Sign Up Button --------------------

signup_button = ctk.CTkButton(
    signup_card,
    text="Create Account",
    width=330,
    height=48,
    corner_radius=10,
    fg_color=purple,
    hover_color=light_purple,
    text_color=fg,
    font=("Segoe UI", 14, "bold"),
    command=signup
)

signup_button.pack(
    pady=7
)


# -------------------- Login Link --------------------

login_frame = ctk.CTkFrame(
    signup_card,
    fg_color="transparent"
)

login_frame.pack(
    pady=(8, 0)
)


login_text = ctk.CTkLabel(
    login_frame,
    text="Already have an account?",
    font=("Segoe UI", 14),
    text_color=dark_purple
)

login_text.pack(
    side="left"
)


login_link = ctk.CTkLabel(
    login_frame,
    text=" Log in",
    font=("Segoe UI", 14, "bold"),
    text_color=purple,
    cursor="hand2"
)

login_link.pack(
    side="left"
)


def login_hover(event):

    login_link.configure(
        font=("Segoe UI", 14, "bold", "underline")
    )


def login_leave(event):

    login_link.configure(
        font=("Segoe UI", 14, "bold")
    )


login_link.bind(
    "<Enter>",
    login_hover
)

login_link.bind(
    "<Leave>",
    login_leave
)

login_link.bind(
    "<Button-1>",
    lambda event: open_login()
)


# -------------------- Start Program --------------------

window.mainloop()
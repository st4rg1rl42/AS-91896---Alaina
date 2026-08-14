"""
Author: Laaibah Ghelani
Date: 14th August, 2026
Purpose: Login page for Alaina.
This file sets up the login window, handles user input, and checks login credentials.
"""

import customtkinter as ctk
from PIL import Image
from accounts import check_login, set_current_user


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


# -------------------- Icons --------------------

user_icon = ctk.CTkImage(
    light_image=Image.open("user.png"),
    size=(19, 19)
)

lock_icon = ctk.CTkImage(
    light_image=Image.open("lock.png"),
    size=(19, 19)
)

eye_off_icon = ctk.CTkImage(
    light_image=Image.open("eye_off.png"),
    size=(19, 19)
)

eye_icon = ctk.CTkImage(
    light_image=Image.open("eye.png"),
    size=(19, 19)
)


# -------------------- Functions --------------------

def open_signup():
    """Open the sign-up page."""

    window.destroy()

    import signup


def toggle_password():
    """Show or hide the password entered by the user."""

    if password_entry.cget("show") == "*":

        # Show password
        password_entry.configure(
            show=""
        )

        eye_off_button.configure(
            image=eye_icon
        )

    else:

        # Hide password
        password_entry.configure(
            show="*"
        )

        eye_off_button.configure(
            image=eye_off_icon
        )


def login():
    """Check whether the account exists and the password is correct."""

    username = username_entry.get().strip()
    password = password_entry.get()

    if not username or not password:

        message_label.configure(
            text="Please enter your username and password.",
            text_color=red
        )

    elif not check_login(
        username,
        password
    ):

        message_label.configure(
            text="Account not found. Please sign up.",
            text_color=red
        )

    else:

        # Remember who has logged in
        set_current_user(
            username
        )

        window.destroy()

        import main


# -------------------- Main Card --------------------

login_card = ctk.CTkFrame(
    window,
    width=430,
    height=480,
    corner_radius=32,
    fg_color=fg,
    border_width=1,
    border_color="#EEE8FA"
)

login_card.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
)

login_card.pack_propagate(False)


# -------------------- Title --------------------

title_label = ctk.CTkLabel(
    login_card,
    text="Alaina",
    font=("Cooper Black", 38, "bold"),
    text_color=purple
)

title_label.pack(
    pady=(38, 0)
)


# -------------------- Subtitle --------------------

subtitle_label = ctk.CTkLabel(
    login_card,
    text="Welcome back! 💜",
    font=("Segoe UI", 14, "bold"),
    text_color=dark_purple
)

subtitle_label.pack(
    pady=(0, 25)
)


# -------------------- Username --------------------

username_frame = ctk.CTkFrame(
    login_card,
    width=340,
    height=52,
    corner_radius=14,
    fg_color=input_bg,
    border_width=2,
    border_color=border_purple
)

username_frame.pack(
    pady=7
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


# -------------------- Password --------------------

password_frame = ctk.CTkFrame(
    login_card,
    width=340,
    height=52,
    corner_radius=14,
    fg_color=input_bg,
    border_width=2,
    border_color=border_purple
)

password_frame.pack(
    pady=7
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


# -------------------- Eye Button --------------------

eye_off_button = ctk.CTkButton(
    password_frame,
    text="",
    image=eye_off_icon,
    width=35,
    height=35,
    fg_color="transparent",
    hover_color="#EDE6FF",
    command=toggle_password
)

eye_off_button.pack(
    side="right",
    padx=10
)


# -------------------- Message --------------------

message_label = ctk.CTkLabel(
    login_card,
    text="",
    font=("Segoe UI", 14),
    text_color=red
)

message_label.pack(
    pady=(12, 2)
)


# -------------------- Login Button --------------------

login_button = ctk.CTkButton(
    login_card,
    text="Login",
    width=330,
    height=48,
    corner_radius=10,
    fg_color=purple,
    hover_color=light_purple,
    text_color=fg,
    font=("Segoe UI", 14, "bold"),
    command=login
)

login_button.pack(
    pady=8
)


# -------------------- Sign Up Link --------------------

signup_frame = ctk.CTkFrame(
    login_card,
    fg_color="transparent"
)

signup_frame.pack(
    pady=(12, 0)
)


signup_text = ctk.CTkLabel(
    signup_frame,
    text="Don't have an account?",
    font=("Segoe UI", 14),
    text_color=dark_purple
)

signup_text.pack(
    side="left"
)


signup_link = ctk.CTkLabel(
    signup_frame,
    text=" Sign up",
    font=("Segoe UI", 14, "bold"),
    text_color=purple,
    cursor="hand2"
)

signup_link.pack(
    side="left"
)


def signup_hover(event):
    """Underline the sign-up link when hovered over."""

    signup_link.configure(
        font=("Segoe UI", 14, "bold", "underline")
    )


def signup_leave(event):
    """Remove the underline from the sign-up link when not hovered over."""

    signup_link.configure(
        font=("Segoe UI", 14, "bold")
    )


signup_link.bind(
    "<Enter>",
    signup_hover
)

signup_link.bind(
    "<Leave>",
    signup_leave
)

signup_link.bind(
    "<Button-1>",
    lambda event: open_signup()
)


# -------------------- Start Program --------------------

window.mainloop()
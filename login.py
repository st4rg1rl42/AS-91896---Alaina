import customtkinter as ctk


# -------------------- Colour Constants --------------------

purple = "#6C4AB6"
light_purple = "#9D8DF1"
bg = "#F7F3FF"
dark_purple = "#33244A"
white = "#FFFFFF"
red = "#D9534F"


# -------------------- Window Setup --------------------

ctk.set_appearance_mode("light")

window = ctk.CTk()
window.title("Alaina")
window.geometry("900x600")
window.minsize(700, 500)

window.configure(fg_color=bg)


# -------------------- Sign Up Page --------------------

signup_frame = ctk.CTkFrame(
    window,
    fg_color=white,
    corner_radius=20
)

signup_frame.pack(
    expand=True,
    padx=100,
    pady=60
)


# Application title
title_label = ctk.CTkLabel(
    signup_frame,
    text="Alaina 🩷",
    font=("Arial", 32, "bold"),
    text_color=purple
)

title_label.pack(
    padx=60,
    pady=(40, 10)
)


subtitle_label = ctk.CTkLabel(
    signup_frame,
    text="Create your profile",
    font=("Arial", 17),
    text_color=dark_purple
)

subtitle_label.pack(
    pady=(0, 30)
)


# username input
username_entry = ctk.CTkEntry(
    signup_frame,
    width=230,
    height=40,
    placeholder_text="Username"
)

username_entry.pack(
    pady=10
)


# Password input
password_entry = ctk.CTkEntry(
    signup_frame,
    width=230,
    height=40,
    placeholder_text="Password",
    show="*"
)

password_entry.pack(
    pady=10
)


# Displays validation messages to the user
message_label = ctk.CTkLabel(
    signup_frame,
    text="",
    font=("Arial", 13),
    text_color=red
)

message_label.pack(
    pady=10
)


def create_account():
    """Validate the username and password entered by the user."""
    username = username_entry.get().strip()
    password = password_entry.get()

    if username == "":
        message_label.configure(text="Please enter an username.")
        return

    if password == "":
        message_label.configure(text="Please enter a password.")
        return

    if len(username) < 3:
        message_label.configure(
            text="Username must contain at least 3 characters."
        )
        return

    if len(password) < 6:
        message_label.configure(
            text="Password must contain at least 6 characters."
        )
        return

    message_label.configure(
        text="Account created successfully!",
        text_color=purple
    )


# Create account button
create_button = ctk.CTkButton(
    signup_frame,
    text="Create Account",
    width=230,
    height=45,
    corner_radius=12,
    fg_color=purple,
    hover_color=light_purple,
    command=create_account
)

create_button.pack(
    pady=10
)


login_label = ctk.CTkLabel(
    signup_frame,
    text="Already have an account? Log in",
    font=("Arial", 13),
    text_color=dark_purple
)

login_label.pack(
    pady=(10, 30)
)


# -------------------- Run Program --------------------

window.mainloop()
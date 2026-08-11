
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

# -------------------- Title --------------------

title_label = ctk.CTkLabel(
    signup_frame,
    text="Alaina 💜",
    font=("Trebuchet MS", 32, "bold"),
    text_color=purple
)

title_label.pack(
    padx=60,
    pady=(40, 10)
)

subtitle_label = ctk.CTkLabel(
    signup_frame,
    text="Create your profile",
    font=("Trebuchet MS", 17),
    text_color=dark_purple
)

subtitle_label.pack(
    pady=(0, 30)
)

# -------------------- Username Input --------------------

username_entry = ctk.CTkEntry(
    signup_frame,
    width=230,
    height=40,
    placeholder_text="Username",
    font=("Trebuchet MS", 13)
)

username_entry.pack(
    pady=10
)

# -------------------- Password Input --------------------

# Frame keeps the password entry and eye button together
password_frame = ctk.CTkFrame(
    signup_frame,
    fg_color="transparent"
)

password_frame.pack(
    pady=10
)

password_entry = ctk.CTkEntry(
    password_frame,
    width=190,
    height=40,
    placeholder_text="Password",
    show="*",
    font=("Trebuchet MS", 13)
)

password_entry.pack(
    side="left"
)

# Button used to show/hide the password
password_visible = False


def toggle_password():
    """Show or hide the password when the eye button is clicked."""
    global password_visible

    if password_visible:
        password_entry.configure(show="*")
        eye_button.configure(text="◉")
        password_visible = False

    else:
        password_entry.configure(show="")
        eye_button.configure(text="◉")
        password_visible = True


eye_button = ctk.CTkButton(
    password_frame,
    text="◉",
    width=40,
    height=40,
    corner_radius=8,
    fg_color=white,
    hover_color="#EDE7FA",
    text_color=dark_purple,
    command=toggle_password
)

eye_button.pack(
    side="left",
    padx=(5, 0)
)

# -------------------- Validation Message --------------------

message_label = ctk.CTkLabel(
    signup_frame,
    text="",
    font=("Trebuchet MS", 13),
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
        message_label.configure(
            text="Please enter a username.",
            text_color=red
        )
        return

    if password == "":
        message_label.configure(
            text="Please enter a password.",
            text_color=red
        )
        return

    if len(username) < 3:
        message_label.configure(
            text="Username must contain at least 3 characters.",
            text_color=red
        )
        return

    if len(password) < 6:
        message_label.configure(
            text="Password must contain at least 6 characters.",
            text_color=red
        )
        return

    message_label.configure(
        text="Account created successfully!",
        text_color=purple
    )


# -------------------- Create Account Button --------------------

create_button = ctk.CTkButton(
    signup_frame,
    text="Create Account",
    width=230,
    height=45,
    corner_radius=12,
    fg_color=purple,
    hover_color=light_purple,
    font=("Trebuchet MS", 14, "bold"),
    command=create_account
)

create_button.pack(
    pady=10
)

# -------------------- Login --------------------

login_label = ctk.CTkLabel(
    signup_frame,
    text="Already have an account? Log in",
    font=("Trebuchet MS", 13),
    text_color=dark_purple
)

login_label.pack(
    pady=(10, 30)
)

# -------------------- Run Program --------------------

window.mainloop()
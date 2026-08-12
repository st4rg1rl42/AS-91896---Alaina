import customtkinter as ctk
from PIL import Image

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

def open_signup():
    """Open the sign-up page."""

    window.destroy()

    import signup

def toggle_password():
    """Show or hide the password entered by the user."""

    if password_entry.cget("show") == "*":
        password_entry.configure(show="")
        eye_button.configure(image=eye_off_icon)
    else:
        password_entry.configure(show="*")
        eye_button.configure(image=eye_icon)


def login():
    """Check that the username and password fields are not empty."""

    username = username_entry.get().strip()
    password = password_entry.get()

    if not username or not password:
        message_label.configure(
            text="Please enter your username and password.",
            text_color=red
        )
    else:
        message_label.configure(
            text="Login successful!",
            text_color=purple
        )


# -------------------- Main Card --------------------

login_card = ctk.CTkFrame(
    window,
    width=420,
    height=470,
    corner_radius=30,
    fg_color=white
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
    text="Welcome Back! 💜",
    font=("Arial", 30, "bold"),
    text_color=purple
)

title_label.pack(pady=(55, 5))


subtitle_label = ctk.CTkLabel(
    login_card,
    text="Log in to your profile",
    font=("Arial", 14),
    text_color=dark_purple
)

subtitle_label.pack(pady=(0, 25))


# -------------------- Username --------------------

username_frame = ctk.CTkFrame(
    login_card,
    width=300,
    height=45,
    corner_radius=22,
    fg_color="#F3EEFF"
)

username_frame.pack(pady=7)
username_frame.pack_propagate(False)


# User icon

username_icon = ctk.CTkLabel(
    username_frame,
    text="",
    image=user_icon
)

username_icon.pack(side="left", padx=(15, 5))


# Username entry

username_entry = ctk.CTkEntry(
    username_frame,
    width=245,
    height=40,
    border_width=0,
    fg_color="transparent",
    text_color=dark_purple,
    placeholder_text="Username",
    placeholder_text_color="#A9A0B8"
)

username_entry.pack(side="left")


# -------------------- Password --------------------

password_frame = ctk.CTkFrame(
    login_card,
    width=300,
    height=45,
    corner_radius=22,
    fg_color="#F3EEFF"
)

password_frame.pack(pady=7)
password_frame.pack_propagate(False)


# Lock icon

password_icon = ctk.CTkLabel(
    password_frame,
    text="",
    image=lock_icon
)

password_icon.pack(side="left", padx=(15, 5))


# Password entry

password_entry = ctk.CTkEntry(
    password_frame,
    width=200,
    height=40,
    border_width=0,
    fg_color="transparent",
    text_color=dark_purple,
    placeholder_text="Password",
    placeholder_text_color="#A9A0B8",
    show="*"
)

password_entry.pack(side="left")


# Eye button

eye_button = ctk.CTkButton(
    password_frame,
    text="",
    image=eye_icon,
    width=35,
    height=35,
    fg_color="transparent",
    hover_color="#E8DFFF",
    command=toggle_password
)

eye_button.pack(side="right", padx=5)


# -------------------- Message --------------------

message_label = ctk.CTkLabel(
    login_card,
    text="",
    font=("Arial", 12),
    text_color=red
)

message_label.pack(pady=(8, 3))


# -------------------- Login Button --------------------

login_button = ctk.CTkButton(
    login_card,
    text="LOG IN",
    width=300,
    height=45,
    corner_radius=22,
    fg_color=purple,
    hover_color=light_purple,
    text_color=white,
    font=("Arial", 14, "bold"),
    command=login
)

login_button.pack(pady=7)


# -------------------- Sign Up Link --------------------

signup_frame = ctk.CTkFrame(
    login_card,
    fg_color="transparent"
)

signup_frame.pack(pady=(8, 0))

signup_text = ctk.CTkLabel(
    signup_frame,
    text="Don't have an account?",
    font=("Arial", 12),
    text_color=dark_purple
)

signup_text.pack(side="left")


signup_link = ctk.CTkLabel(
    signup_frame,
    text=" Sign up",
    font=("Arial", 12, "bold"),
    text_color=purple,
    cursor="hand2"
)

signup_link.pack(side="left")


def signup_hover(event):
    signup_link.configure(font=("Arial", 12, "bold", "underline"))


def signup_leave(event):
    signup_link.configure(font=("Arial", 12, "bold"))


signup_link.bind("<Enter>", signup_hover)
signup_link.bind("<Leave>", signup_leave)
signup_link.bind("<Button-1>", lambda event: open_signup())


# -------------------- Start Program --------------------
window.mainloop()

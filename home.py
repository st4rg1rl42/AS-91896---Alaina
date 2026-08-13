import customtkinter as ctk
import importlib

# -------------------- Colours --------------------

purple = "#6C4AB6"
light_purple = "#9D8DF1"
bg = "#D6C3FC"
dark_purple = "#33244A"
fg = "#EAE0FD"
input_bg = "#FBF9FF"
border_purple = "#B9A8E8"
red = "#D9534F"

# Tile colours
pink_tile = "#F3D6E8"
blue_tile = "#D6E5F5"
green_tile = "#DCEBD9"
peach_tile = "#F6DEC9"

# -------------------- Window Setup --------------------

ctk.set_appearance_mode("light")

window = ctk.CTk()
window.title("Alaina")
window.geometry("900x600")
window.minsize(700, 500)
window.configure(fg_color=bg)

# -------------------- Fonts --------------------

title_font = ("Segoe UI", 32, "bold")
heading_font = ("Trebuchet MS", 19, "bold")
main_font = ("Segoe UI", 13)
small_font = ("Segoe UI", 11)
button_font = ("Segoe UI", 13, "bold")

# -------------------- Functions --------------------

def open_page(page):
    """Open a different page."""
    message_label.configure(
        text=f"",
        text_color=purple
    )


def logout():
    """Return to the login page."""
    window.destroy()

    import login
    importlib.reload(login)

# -------------------- Top Bar --------------------

top_bar = ctk.CTkFrame(
    window,
    height=75,
    corner_radius=0,
    fg_color=fg
)

top_bar.pack(
    fill="x",
    padx=0,
    pady=0
)

top_bar.pack_propagate(False)

# -------------------- Logo --------------------

logo_label = ctk.CTkLabel(
    top_bar,
    text="Alaina",
    font=("Segoe UI", 28, "bold"),
    text_color=purple
)

logo_label.pack(
    side="left",
    padx=35
)

# -------------------- Profile Button --------------------

profile_button = ctk.CTkButton(
    top_bar,
    text="Profile",
    width=90,
    height=38,
    corner_radius=10,
    fg_color="#EEE7FC",
    hover_color="#DED2F5",
    text_color=dark_purple,
    font=small_font,
    command=lambda: open_page("Profile")
)

profile_button.pack(
    side="right",
    padx=(5, 20)
)

# -------------------- Logout Button --------------------

logout_button = ctk.CTkButton(
    top_bar,
    text="Log out",
    width=90,
    height=38,
    corner_radius=10,
    fg_color=purple,
    hover_color=light_purple,
    text_color=fg,
    font=small_font,
    command=logout
)

logout_button.pack(
    side="right",
    padx=5
)

# -------------------- Welcome Section --------------------

welcome_frame = ctk.CTkFrame(
    window,
    fg_color="transparent"
)

welcome_frame.pack(
    pady=(30, 10)
)

welcome_label = ctk.CTkLabel(
    welcome_frame,
    text="Welcome back! 💜",
    font=title_font,
    text_color=purple
)

welcome_label.pack()

welcome_subtitle = ctk.CTkLabel(
    welcome_frame,
    text="What do you need help with today?",
    font=("Segoe UI", 14),
    text_color=dark_purple
)

welcome_subtitle.pack(
    pady=(2, 0)
)

# -------------------- Main Options --------------------

options_frame = ctk.CTkFrame(
    window,
    fg_color="transparent"
)

options_frame.pack(
    padx=30,
    pady=15,
    fill="both",
    expand=True
)

options_frame.grid_columnconfigure(0, weight=1)
options_frame.grid_columnconfigure(1, weight=1)
options_frame.grid_rowconfigure(0, weight=1)
options_frame.grid_rowconfigure(1, weight=1)

# -------------------- Anonymous Discussions --------------------

discussion_card = ctk.CTkButton(
    options_frame,
    text="Anonymous Discussions 💬  \n\n"
         "Talk, share and connect with\n"
         "other students anonymously.",
    width=300,
    height=150,
    corner_radius=20,
    fg_color=pink_tile,
    hover_color="#EAC5DA",
    text_color=dark_purple,
    font=main_font,
    command=lambda: open_page("Anonymous Discussions")
)

discussion_card.grid(
    row=0,
    column=0,
    padx=10,
    pady=10,
    sticky="nsew"
)

# -------------------- Academic Help --------------------

academic_card = ctk.CTkButton(
    options_frame,
    text="📚  Academic Help\n\n"
         "Tips for study, school stress\n"
         "and staying organised.",
    width=300,
    height=150,
    corner_radius=20,
    fg_color=blue_tile,
    hover_color="#C4D9EC",
    text_color=dark_purple,
    font=main_font,
    command=lambda: open_page("Academic Help")
)

academic_card.grid(
    row=0,
    column=1,
    padx=10,
    pady=10,
    sticky="nsew"
)

# -------------------- Advice --------------------

advice_card = ctk.CTkButton(
    options_frame,
    text="💡  Life & Social Advice\n\n"
         "Get advice about friendships,\n"
         "school and everyday situations.",
    width=300,
    height=150,
    corner_radius=20,
    fg_color=peach_tile,
    hover_color="#EFCDB5",
    text_color=dark_purple,
    font=main_font,
    command=lambda: open_page("Life & Social Advice")
)

advice_card.grid(
    row=1,
    column=0,
    padx=10,
    pady=10,
    sticky="nsew"
)

# -------------------- Support --------------------

support_card = ctk.CTkButton(
    options_frame,
    text="🧠  Support & Guidance\n\n"
         "Find helpful information and\n"
         "support services for students.",
    width=300,
    height=150,
    corner_radius=20,
    fg_color=green_tile,
    hover_color="#C9DEC5",
    text_color=dark_purple,
    font=main_font,
    command=lambda: open_page("Support & Guidance")
)

support_card.grid(
    row=1,
    column=1,
    padx=10,
    pady=10,
    sticky="nsew"
)

# -------------------- Message --------------------

message_label = ctk.CTkLabel(
    window,
    text="",
    font=small_font,
    text_color=purple
)

message_label.pack(
    pady=(0, 10)
)

# -------------------- Start Program --------------------

window.mainloop()
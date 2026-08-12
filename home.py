import customtkinter as ctk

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
window.minsize(700, 500)
window.configure(fg_color=bg)

# -------------------- Fonts --------------------

title_font = ("Segoe UI", 32, "bold")
heading_font = ("Segoe UI", 20, "bold")
main_font = ("Segoe UI", 13)
small_font = ("Segoe UI", 11)
button_font = ("Segoe UI", 13, "bold")


# -------------------- Functions --------------------

def open_page(page):
    """Open a different page."""

    # These will be connected to the actual pages later.
    message_label.configure(
        text=f"{page} page coming soon!",
        text_color=purple
    )


def logout():
    """Return to the login page."""

    window.destroy()
    import login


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
    font=("Segoe Script", 28, "bold"),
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
    text="💬\n\nAnonymous Discussions\n\nTalk, share and connect with\nother students anonymously.",
    width=300,
    height=150,
    corner_radius=20,
    fg_color=fg,
    hover_color="#EEE7FC",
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
    text="📚\n\nAcademic Help\n\nTips for study, school stress\nand staying organised.",
    width=300,
    height=150,
    corner_radius=20,
    fg_color=fg,
    hover_color="#EEE7FC",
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
    text="💡\n\nLife & Social Advice\n\nGet advice about friendships,\nschool and everyday situations.",
    width=300,
    height=150,
    corner_radius=20,
    fg_color=fg,
    hover_color="#EEE7FC",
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
    text="🧠\n\nSupport & Guidance\n\nFind helpful information and\nsupport services for students.",
    width=300,
    height=150,
    corner_radius=20,
    fg_color=fg,
    hover_color="#EEE7FC",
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
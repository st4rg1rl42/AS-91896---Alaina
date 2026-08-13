import customtkinter as ctk


# -------------------- Colours --------------------

purple = "#6C4AB6"
light_purple = "#9D8DF1"
fg = "#EAE0FD"
dark_purple = "#33244A"

# Navigation colours
home_colour = "#F3D6E8"
home_hover = "#EAC5DA"

profile_colour = "#D6E5F5"
profile_hover = "#C4D9EC"

settings_colour = "#DCEBD9"
settings_hover = "#C9DEC5"

logout_colour = purple
logout_hover = light_purple


# -------------------- Fonts --------------------

nav_font = ("Segoe UI", 11, "bold")
logo_font = ("Segoe UI", 28, "bold")


# -------------------- Navigation Bar --------------------

def create_navbar(window, navigate, logout, show_home=True):
    """
    Creates the navigation bar at the top of the window.
    """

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
        font=logo_font,
        text_color=purple
    )

    logo_label.pack(
        side="left",
        padx=35
    )

    # -------------------- Home --------------------

    if show_home:

        home_button = ctk.CTkButton(
            top_bar,
            text="Home",
            width=80,
            height=38,
            corner_radius=10,
            fg_color=home_colour,
            hover_color=home_hover,
            text_color=dark_purple,
            font=nav_font,
            command=lambda: navigate("Home")
        )

        home_button.pack(
            side="right",
            padx=5
        )

    # -------------------- Profile --------------------

    profile_button = ctk.CTkButton(
        top_bar,
        text="Profile",
        width=80,
        height=38,
        corner_radius=10,
        fg_color=profile_colour,
        hover_color=profile_hover,
        text_color=dark_purple,
        font=nav_font,
        command=lambda: navigate("Profile")
    )

    profile_button.pack(
        side="right",
        padx=5
    )

    # -------------------- Settings --------------------

    settings_button = ctk.CTkButton(
        top_bar,
        text="Settings",
        width=80,
        height=38,
        corner_radius=10,
        fg_color=settings_colour,
        hover_color=settings_hover,
        text_color=dark_purple,
        font=nav_font,
        command=lambda: navigate("Settings")
    )

    settings_button.pack(
        side="right",
        padx=5
    )

    # -------------------- Logout --------------------

    logout_button = ctk.CTkButton(
        top_bar,
        text="Log out",
        width=85,
        height=38,
        corner_radius=10,
        fg_color=logout_colour,
        hover_color=logout_hover,
        text_color=fg,
        font=nav_font,
        command=logout
    )

    logout_button.pack(
        side="right",
        padx=(5, 20)
    )

    return top_bar
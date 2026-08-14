"""
Author: Laaibah Ghelani
Date: 14th August, 2026
Purpose: Navigation bar for Alaina.
This file sets up the navigation bar that appears at the bottom of the main window.
"""

import customtkinter as ctk


# -------------------- Colours --------------------

purple = "#6C4AB6"
light_purple = "#9D8DF1"
fg = "#EAE0FD"
dark_purple = "#33244A"

# Navigation colours
home_colour = "#F3D6E8"
home_hover = "#EAC5DA"

advice_colour = "#D6E5F5"
advice_hover = "#C4D9EC"

study_colour = "#DDEFD8"
study_hover = "#C9DEC5"

logout_colour = purple
logout_hover = light_purple


# -------------------- Fonts --------------------

nav_font = ("Segoe UI", 11, "bold")
logo_font = ("Segoe UI", 28, "bold")


# -------------------- Navigation Bar --------------------

def create_navbar(window, navigate, logout, show_home=True):

    top_bar = ctk.CTkFrame(
        window,
        height=75,
        corner_radius=0,
        fg_color=fg
    )

    # Keep navbar fixed at the bottom
    top_bar.pack(
        side="bottom",
        fill="x",
        padx=0,
        pady=0
    )

    top_bar.pack_propagate(False)

    # ==================================================
    # LOGO
    # ==================================================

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

    # ==================================================
    # NAVIGATION BUTTONS
    # ==================================================

    nav_frame = ctk.CTkFrame(
        top_bar,
        fg_color="transparent"
    )

    nav_frame.pack(
        side="right",
        padx=20,
        pady=10
    )

    # -------------------- Home --------------------

    if show_home:

        home_button = ctk.CTkButton(
            nav_frame,
            text="Home",
            width=85,
            height=38,
            corner_radius=10,
            fg_color=home_colour,
            hover_color=home_hover,
            text_color=dark_purple,
            font=nav_font,
            cursor="hand2",
            command=lambda: navigate("Home")
        )

        home_button.pack(
            side="left",
            padx=5
        )

    # -------------------- Advice --------------------
    # Opens discussions.py

    advice_button = ctk.CTkButton(
        nav_frame,
        text="Advice",
        width=85,
        height=38,
        corner_radius=10,
        fg_color=advice_colour,
        hover_color=advice_hover,
        text_color=dark_purple,
        font=nav_font,
        cursor="hand2",
        command=lambda: navigate("Discussions & Advice")
    )

    advice_button.pack(
        side="left",
        padx=5
    )

    # -------------------- Study --------------------
    # Opens academic.py

    study_button = ctk.CTkButton(
        nav_frame,
        text="Study",
        width=85,
        height=38,
        corner_radius=10,
        fg_color=study_colour,
        hover_color=study_hover,
        text_color=dark_purple,
        font=nav_font,
        cursor="hand2",
        command=lambda: navigate("Study")
    )

    study_button.pack(
        side="left",
        padx=5
    )

    # -------------------- Logout --------------------

    logout_button = ctk.CTkButton(
        nav_frame,
        text="Log out",
        width=90,
        height=38,
        corner_radius=10,
        fg_color=logout_colour,
        hover_color=logout_hover,
        text_color=fg,
        font=nav_font,
        cursor="hand2",
        command=logout
    )

    logout_button.pack(
        side="left",
        padx=5
    )

    return top_bar
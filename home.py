"""
Author: Laaibah Ghelani
Date: 14th August, 2026
Purpose: Home file for Alaina.
This file sets up the home page, navigation bar, and handles page navigation.
"""

import customtkinter as ctk


# -------------------- Colours --------------------

purple = "#6C4AB6"
light_purple = "#9D8DF1"
bg = "#D6C3FC"
dark_purple = "#33244A"

# Tile colours
pink_tile = "#F3D6E8"
blue_tile = "#D6E5F5"

# Tile hover colours
pink_hover = "#EAC5DA"
blue_hover = "#C4D9EC"


# -------------------- Fonts --------------------

title_font = ("Segoe UI", 32, "bold")
heading_font = ("Trebuchet MS", 22, "bold")
main_font = ("Segoe UI", 14)


# -------------------- Home Page --------------------

def create_page(parent, navigate):

    page = ctk.CTkFrame(
        parent,
        fg_color=bg
    )

    page.pack(
        fill="both",
        expand=True
    )


    # -------------------- Welcome Section --------------------

    welcome_frame = ctk.CTkFrame(
        page,
        fg_color="transparent"
    )

    welcome_frame.pack(
        pady=(35, 15)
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
        page,
        fg_color="transparent"
    )

    options_frame.pack(
        fill="both",
        expand=True,
        padx=50,
        pady=(15, 50)
    )

    # Make both columns equal width
    options_frame.grid_columnconfigure(
        0,
        weight=1
    )

    options_frame.grid_columnconfigure(
        1,
        weight=1
    )

    # Make the row expand vertically
    options_frame.grid_rowconfigure(
        0,
        weight=1
    )


    # -------------------- Card Function --------------------

    def create_card(
        parent,
        emoji,
        title,
        description,
        colour,
        hover_colour,
        command
    ):
        """Create a large clickable information card."""

        card = ctk.CTkFrame(
            parent,
            corner_radius=25,
            fg_color=colour,
            border_width=0,
            cursor="hand2"
        )


        # -------------------- Hover --------------------

        def on_enter(event):
            card.configure(
                fg_color=hover_colour
            )

        def on_leave(event):
            card.configure(
                fg_color=colour
            )

        card.bind(
            "<Enter>",
            on_enter
        )

        card.bind(
            "<Leave>",
            on_leave
        )


        # -------------------- Click --------------------

        def click_card(event):
            command()


        card.bind(
            "<Button-1>",
            click_card
        )


        # -------------------- Card Content --------------------

        content_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        content_frame.pack(
            expand=True
        )

        content_frame.bind(
            "<Button-1>",
            click_card
        )


        # -------------------- Emoji --------------------

        emoji_label = ctk.CTkLabel(
            content_frame,
            text=emoji,
            font=("Segoe UI Emoji", 42),
            text_color=dark_purple,
            cursor="hand2"
        )

        emoji_label.pack(
            pady=(35, 12)
        )

        emoji_label.bind(
            "<Button-1>",
            click_card
        )


        # -------------------- Title --------------------

        title_label = ctk.CTkLabel(
            content_frame,
            text=title,
            font=heading_font,
            text_color=dark_purple,
            cursor="hand2"
        )

        title_label.pack(
            pady=(0, 12)
        )

        title_label.bind(
            "<Button-1>",
            click_card
        )


        # -------------------- Description --------------------

        description_label = ctk.CTkLabel(
            content_frame,
            text=description,
            font=main_font,
            text_color=dark_purple,
            justify="center",
            cursor="hand2"
        )

        description_label.pack(
            pady=(0, 35)
        )

        description_label.bind(
            "<Button-1>",
            click_card
        )


        return card


    # -------------------- Discussions & Advice --------------------

    discussion_card = create_card(
        options_frame,
        "💬",
        "Discussions & Advice",
        "Talk, share and get advice about\nschool, friendships and everyday life.",
        pink_tile,
        pink_hover,
        lambda: navigate("Discussions & Advice")
    )

    discussion_card.grid(
        row=0,
        column=0,
        padx=(0, 15),
        pady=10,
        sticky="nsew"
    )


    # -------------------- Study --------------------

    study_card = create_card(
        options_frame,
        "📚",
        "Study",
        "Find study tips, manage academic stress\nand stay organised with school.",
        blue_tile,
        blue_hover,
        lambda: navigate("Study")
    )

    study_card.grid(
        row=0,
        column=1,
        padx=(15, 0),
        pady=10,
        sticky="nsew"
    )


    return page
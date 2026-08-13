import customtkinter as ctk


# -------------------- Colours --------------------

purple = "#6C4AB6"
light_purple = "#9D8DF1"
bg = "#D6C3FC"
dark_purple = "#33244A"

# Tile colours
pink_tile = "#F3D6E8"
blue_tile = "#D6E5F5"
green_tile = "#DCEBD9"
peach_tile = "#F6DEC9"

# Tile hover colours
pink_hover = "#EAC5DA"
blue_hover = "#C4D9EC"
green_hover = "#C9DEC5"
peach_hover = "#EFCDB5"


# -------------------- Fonts --------------------

title_font = ("Segoe UI", 32, "bold")
heading_font = ("Trebuchet MS", 20, "bold")
main_font = ("Segoe UI", 13)
small_font = ("Segoe UI", 11)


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
        page,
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

    # -------------------- Card Function --------------------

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
        """Create a clickable information card."""

        card = ctk.CTkFrame(
            parent,
            corner_radius=20,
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

        # Only the card controls hovering
        card.bind(
            "<Enter>",
            on_enter
        )

        card.bind(
            "<Leave>",
            on_leave
        )

        # -------------------- Click --------------------

        card.bind(
            "<Button-1>",
            lambda event: command()
        )

        # -------------------- Title Row --------------------

        title_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        title_frame.pack(
            pady=(25, 5)
        )

        # -------------------- Emoji --------------------

        emoji_label = ctk.CTkLabel(
            title_frame,
            text=emoji,
            font=("Segoe UI Emoji", 25),
            text_color=dark_purple,
            cursor="hand2"
        )

        emoji_label.pack(
            side="left",
            padx=(0, 8)
        )

        emoji_label.bind(
            "<Button-1>",
            lambda event: command()
        )

        # -------------------- Title --------------------

        title_label = ctk.CTkLabel(
            title_frame,
            text=title,
            font=heading_font,
            text_color=dark_purple,
            cursor="hand2"
        )

        title_label.pack(
            side="left"
        )

        title_label.bind(
            "<Button-1>",
            lambda event: command()
        )

        # -------------------- Description --------------------

        description_label = ctk.CTkLabel(
            card,
            text=description,
            font=main_font,
            text_color=dark_purple,
            justify="center",
            cursor="hand2"
        )

        description_label.pack(
            pady=(5, 20)
        )

        description_label.bind(
            "<Button-1>",
            lambda event: command()
        )

        return card

    # -------------------- Anonymous Discussions --------------------

    discussion_card = create_card(
        options_frame,
        "💬",
        "Anonymous Discussions",
        "Talk, share and connect with\nother students anonymously.",
        pink_tile,
        pink_hover,
        lambda: navigate("Anonymous Discussions")
    )

    discussion_card.grid(
        row=0,
        column=0,
        padx=10,
        pady=10,
        sticky="nsew"
    )

    # -------------------- Academic Help --------------------

    academic_card = create_card(
        options_frame,
        "📚",
        "Academic Help",
        "Tips for study, school stress\nand staying organised.",
        blue_tile,
        blue_hover,
        lambda: navigate("Academic Help")
    )

    academic_card.grid(
        row=0,
        column=1,
        padx=10,
        pady=10,
        sticky="nsew"
    )

    # -------------------- Life & Social Advice --------------------

    advice_card = create_card(
        options_frame,
        "💡",
        "Life & Social Advice",
        "Get advice about friendships,\nschool and everyday situations.",
        peach_tile,
        peach_hover,
        lambda: navigate("Life & Social Advice")
    )

    advice_card.grid(
        row=1,
        column=0,
        padx=10,
        pady=10,
        sticky="nsew"
    )

    # -------------------- Support & Guidance --------------------

    support_card = create_card(
        options_frame,
        "🧠",
        "Support & Guidance",
        "Find helpful information and\nsupport services for students.",
        green_tile,
        green_hover,
        lambda: navigate("Support & Guidance")
    )

    support_card.grid(
        row=1,
        column=1,
        padx=10,
        pady=10,
        sticky="nsew"
    )

    return page
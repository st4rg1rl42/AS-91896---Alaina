import customtkinter as ctk


# -------------------- Colours --------------------

purple = "#6C4AB6"
light_purple = "#9D8DF1"
bg = "#D6C3FC"
dark_purple = "#33244A"

pink = "#F3D6E8"
blue = "#D6E5F5"
green = "#DDEFD8"
yellow = "#F7E9C8"


# -------------------- Create Page --------------------

def create_page(parent):

    page = ctk.CTkFrame(
        parent,
        fg_color=bg
    )

    # -------------------- Header --------------------

    title = ctk.CTkLabel(
        page,
        text="Academic Help",
        font=("Arial", 28, "bold"),
        text_color=dark_purple
    )

    title.pack(
        anchor="w",
        padx=40,
        pady=(30, 5)
    )

    subtitle = ctk.CTkLabel(
        page,
        text="Find resources, study strategies and help for your subjects.",
        font=("Arial", 14),
        text_color=dark_purple
    )

    subtitle.pack(
        anchor="w",
        padx=40,
        pady=(0, 25)
    )

    # -------------------- Subject Area --------------------

    subjects_frame = ctk.CTkFrame(
        page,
        fg_color="transparent"
    )

    subjects_frame.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=(0, 30)
    )

    # -------------------- Open Subject --------------------

    def open_subject(subject):

        print("Opening:", subject)

    # -------------------- Subject Tile --------------------

    def create_subject_tile(
        parent,
        row,
        column,
        icon,
        title_text,
        description,
        colour
    ):

        tile = ctk.CTkFrame(
            parent,
            fg_color=colour,
            corner_radius=20
        )

        tile.grid(
            row=row,
            column=column,
            padx=8,
            pady=8,
            sticky="nsew"
        )

        # Make the tile clickable
        tile.bind(
            "<Button-1>",
            lambda event: open_subject(title_text)
        )

        icon_label = ctk.CTkLabel(
            tile,
            text=icon,
            font=("Arial", 30),
            text_color=dark_purple
        )

        icon_label.pack(
            pady=(20, 5)
        )

        icon_label.bind(
            "<Button-1>",
            lambda event: open_subject(title_text)
        )

        title_label = ctk.CTkLabel(
            tile,
            text=title_text,
            font=("Arial", 18, "bold"),
            text_color=dark_purple
        )

        title_label.pack(
            pady=(0, 5)
        )

        title_label.bind(
            "<Button-1>",
            lambda event: open_subject(title_text)
        )

        description_label = ctk.CTkLabel(
            tile,
            text=description,
            font=("Arial", 12),
            text_color=dark_purple,
            wraplength=220,
            justify="center"
        )

        description_label.pack(
            padx=15,
            pady=(0, 20)
        )

        description_label.bind(
            "<Button-1>",
            lambda event: open_subject(title_text)
        )

        return tile

    # -------------------- Grid Layout --------------------

    for column in range(2):
        subjects_frame.grid_columnconfigure(
            column,
            weight=1
        )

    for row in range(3):
        subjects_frame.grid_rowconfigure(
            row,
            weight=1
        )

    # -------------------- Subjects --------------------

    create_subject_tile(
        subjects_frame,
        0,
        0,
        "📐",
        "Maths",
        "Algebra, graphs, statistics and more",
        pink
    )

    create_subject_tile(
        subjects_frame,
        0,
        1,
        "🧪",
        "Science",
        "Biology, chemistry and physics",
        blue
    )

    create_subject_tile(
        subjects_frame,
        1,
        0,
        "📖",
        "English",
        "Writing, texts, essays and reading",
        green
    )

    create_subject_tile(
        subjects_frame,
        1,
        1,
        "💻",
        "Digital Tech",
        "Coding, projects and digital technology",
        yellow
    )

    create_subject_tile(
        subjects_frame,
        2,
        0,
        "🌏",
        "Social Sciences",
        "History, geography and social studies",
        blue
    )

    create_subject_tile(
        subjects_frame,
        2,
        1,
        "📚",
        "Other",
        "Other subjects and general study help",
        pink
    )

    # -------------------- Show Page --------------------

    page.pack(
        fill="both",
        expand=True
    )

    return page
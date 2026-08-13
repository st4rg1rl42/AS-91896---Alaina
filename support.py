import customtkinter as ctk


# -------------------- Colours --------------------

bg = "#D6C3FC"
dark_purple = "#33244A"
tile_colour = "#DCEBD9"


# -------------------- Page --------------------

def create_page(parent):

    page = ctk.CTkFrame(
        parent,
        fg_color=bg
    )

    page.pack(
        fill="both",
        expand=True
    )

    # -------------------- Heading --------------------

    title = ctk.CTkLabel(
        page,
        text="🧠  Support & Guidance",
        font=("Trebuchet MS", 28, "bold"),
        text_color=dark_purple
    )

    title.pack(
        pady=(40, 5)
    )

    subtitle = ctk.CTkLabel(
        page,
        text="Helpful information and support for students.",
        font=("Segoe UI", 14),
        text_color=dark_purple
    )

    subtitle.pack(
        pady=(0, 25)
    )

    # -------------------- Main Card --------------------

    card = ctk.CTkFrame(
        page,
        width=600,
        height=250,
        corner_radius=20,
        fg_color=tile_colour
    )

    card.pack(
        padx=40,
        pady=10
    )

    card.pack_propagate(False)

    message = ctk.CTkLabel(
        card,
        text="Support resources coming soon! 🌱",
        font=("Segoe UI", 18, "bold"),
        text_color=dark_purple
    )

    message.pack(
        pady=(75, 10)
    )

    description = ctk.CTkLabel(
        card,
        text="Helpful resources and links to\n"
             "student support services will go here.",
        font=("Segoe UI", 13),
        text_color=dark_purple
    )

    description.pack()

    return page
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

    # -------------------- Title --------------------

    title = ctk.CTkLabel(
        page,
        text="Anonymous Discussions",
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
        text="A place to share, ask questions and talk anonymously.",
        font=("Arial", 14),
        text_color=dark_purple
    )

    subtitle.pack(
        anchor="w",
        padx=40,
        pady=(0, 20)
    )

    # -------------------- Create Post --------------------

    post_box = ctk.CTkFrame(
        page,
        fg_color="#F7F3FF",
        corner_radius=18
    )

    post_box.pack(
        fill="x",
        padx=40,
        pady=(0, 15)
    )

    post_title = ctk.CTkLabel(
        post_box,
        text="What's on your mind?",
        font=("Arial", 18, "bold"),
        text_color=dark_purple
    )

    post_title.pack(
        anchor="w",
        padx=20,
        pady=(15, 8)
    )

    post_entry = ctk.CTkTextbox(
        post_box,
        height=70,
        corner_radius=12,
        fg_color="white",
        text_color=dark_purple,
        font=("Arial", 14)
    )

    post_entry.pack(
        fill="x",
        padx=20,
        pady=(0, 10)
    )

    post_button = ctk.CTkButton(
        post_box,
        text="Post anonymously",
        fg_color=purple,
        hover_color="#57399A",
        corner_radius=10,
        command=lambda: make_post()
    )

    post_button.pack(
        anchor="e",
        padx=20,
        pady=(0, 15)
    )

    # -------------------- Feed --------------------

    feed = ctk.CTkScrollableFrame(
        page,
        fg_color="transparent"
    )

    feed.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=(0, 25)
    )

    # -------------------- Make Post --------------------

    def make_post():

        text = post_entry.get("1.0", "end").strip()

        if text == "":
            return

        add_post(
            "anonymous_student",
            text,
            "#F7F3FF"
        )

        post_entry.delete("1.0", "end")

    # -------------------- Add Post --------------------

    def add_post(username, text, colour):

        post = ctk.CTkFrame(
            feed,
            fg_color=colour,
            corner_radius=18
        )

        post.pack(
            fill="x",
            pady=7
        )

        username_label = ctk.CTkLabel(
            post,
            text="@" + username,
            font=("Arial", 13, "bold"),
            text_color=dark_purple
        )

        username_label.pack(
            anchor="w",
            padx=20,
            pady=(15, 3)
        )

        text_label = ctk.CTkLabel(
            post,
            text=text,
            font=("Arial", 15),
            text_color=dark_purple,
            wraplength=650,
            justify="left"
        )

        text_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 12)
        )

        buttons = ctk.CTkFrame(
            post,
            fg_color="transparent"
        )

        buttons.pack(
            anchor="w",
            padx=15,
            pady=(0, 12)
        )

        like_button = ctk.CTkButton(
            buttons,
            text="♡ 0",
            width=70,
            height=30,
            fg_color="transparent",
            hover_color="#FFFFFF",
            text_color=dark_purple
        )

        like_button.pack(
            side="left",
            padx=5
        )

        like_button.configure(
            command=lambda: like(like_button)
        )

        # -------------------- Reply --------------------

        reply_button = ctk.CTkButton(
            buttons,
            text="💬 Reply",
            width=80,
            height=30,
            fg_color="transparent",
            hover_color="#FFFFFF",
            text_color=dark_purple
        )

        reply_button.pack(
            side="left",
            padx=5
        )


        def show_reply_box():

            # Prevent multiple reply boxes
            if hasattr(post, "reply_box"):
                return

            reply_box = ctk.CTkFrame(
                post,
                fg_color="#F7F3FF",
                corner_radius=12
            )

            reply_box.pack(
                fill="x",
                padx=15,
                pady=(0, 15)
            )

            post.reply_box = reply_box

            reply_entry = ctk.CTkEntry(
                reply_box,
                placeholder_text="Write a reply anonymously...",
                height=38,
                corner_radius=10,
                fg_color="white",
                text_color=dark_purple
            )

            reply_entry.pack(
                side="left",
                fill="x",
                expand=True,
                padx=(10, 5),
                pady=10
            )

            send_button = ctk.CTkButton(
                reply_box,
                text="Send",
                width=60,
                height=38,
                corner_radius=10,
                fg_color=purple,
                hover_color="#57399A",
                command=lambda: send_reply(
                    reply_entry,
                    reply_box
                )
            )

            send_button.pack(
                side="right",
                padx=(5, 10),
                pady=10
            )

            reply_entry.focus()


        def send_reply(entry, reply_box):

            reply = entry.get().strip()

            if reply == "":
                return

            reply_label = ctk.CTkLabel(
                post,
                text="@anonymous_student  " + reply,
                font=("Arial", 13),
                text_color=dark_purple,
                wraplength=600,
                justify="left"
            )

            reply_label.pack(
                anchor="w",
                padx=25,
                pady=(0, 10)
            )

            reply_box.destroy()

            if hasattr(post, "reply_box"):
                del post.reply_box


        reply_button.configure(
            command=show_reply_box
        )

    # -------------------- Like --------------------

    def like(button):

        if button.cget("text") == "♡ 0":
            button.configure(text="♥ 1")
        else:
            button.configure(text="♡ 0")

    # -------------------- Example Posts --------------------

    add_post(
        " bear123",
        "Im hope this website is an excellence",
        pink
    )

    add_post(
        "foxy123",
        "The internal is due tommorow, am i cooked",
        blue
    )

    add_post(
        "BOB",
        "I love digital technology<3",
        green
    )

    add_post(
        "anonymous_student",
        "What are everyone's favourite ways to actually relax after school?",
        yellow
    )


    # -------------------- Show Page --------------------

    page.pack(
        fill="both",
        expand=True
    )

    return page
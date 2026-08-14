"""
Author: Laaibah Ghelani
Date: 14th August, 2026
Purpose: Discussion forum page for Alaina.
"""

import customtkinter as ctk
from accounts import (
    get_current_user,
    load_posts,
    create_post,
    add_reply,
    toggle_like,
    delete_post
)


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
        text="Discussions: The world awaits your thoughts!",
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
        text="A place to share, ask questions and talk without anyone ever know who you are. The possibilities are endless",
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
        text="Post",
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

        text = post_entry.get(
            "1.0",
            "end"
        ).strip()

        if text == "":
            return

        # Save the post
        successful = create_post(text)

        if successful:

            # Refresh the feed
            refresh_feed()

            post_entry.delete(
                "1.0",
                "end"
            )

    # -------------------- Refresh Feed --------------------

    def refresh_feed():

        # Remove existing posts
        for widget in feed.winfo_children():
            widget.destroy()

        posts = load_posts()

        if not posts:

            empty_label = ctk.CTkLabel(
                feed,
                text="No discussions yet. Be the first to post!",
                font=("Arial", 15),
                text_color=dark_purple
            )

            empty_label.pack(
                pady=30
            )

            return

        # Display newest posts first
        for post in reversed(posts):

            add_post(
                post
            )

    # -------------------- Add Post --------------------

    def add_post(post_data):

        post_id = post_data["id"]
        username = post_data["username"]
        text = post_data["text"]

        # Pick a colour based on the post ID
        colours = [
            pink,
            blue,
            green,
            yellow
        ]

        colour = colours[
            (post_id - 1) % len(colours)
        ]

        # -------------------- Post Frame --------------------

        post = ctk.CTkFrame(
            feed,
            fg_color=colour,
            corner_radius=18
        )

        post.pack(
            fill="x",
            pady=7
        )

        # -------------------- Username --------------------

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

        # -------------------- Post Text --------------------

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

        # -------------------- Buttons --------------------

        buttons = ctk.CTkFrame(
            post,
            fg_color="transparent"
        )

        buttons.pack(
            anchor="w",
            padx=15,
            pady=(0, 5)
        )

        # -------------------- Like Button --------------------

        current_username = get_current_user()

        likes = post_data.get(
            "likes",
            []
        )

        if current_username in likes:
            like_text = "♥ " + str(len(likes))
        else:
            like_text = "♡ " + str(len(likes))

        like_button = ctk.CTkButton(
            buttons,
            text=like_text,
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

        def like_post():

            toggle_like(post_id)

            refresh_feed()

        like_button.configure(
            command=like_post
        )

        # -------------------- Reply Button --------------------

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

        # -------------------- Reply Box --------------------

        def show_reply_box():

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
                pady=(0, 10)
            )

            post.reply_box = reply_box

            reply_entry = ctk.CTkEntry(
                reply_box,
                placeholder_text="Write a reply ...",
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
                hover_color="#57399A"
            )

            send_button.pack(
                side="right",
                padx=(5, 10),
                pady=10
            )

            def send_reply():

                reply = reply_entry.get().strip()

                if reply == "":
                    return

                successful = add_reply(
                    post_id,
                    reply
                )

                if successful:
                    refresh_feed()

            send_button.configure(
                command=send_reply
            )

            reply_entry.focus()

        reply_button.configure(
            command=show_reply_box
        )


        # -------------------- Delete Button --------------------

        if username == get_current_user():

            delete_button = ctk.CTkButton(
                buttons,
                text="🗑 Delete",
                width=80,
                height=30,
                fg_color="transparent",
                hover_color="#FFFFFF",
                text_color=dark_purple
            )

            delete_button.pack(
                side="left",
                padx=5
            )

            def delete_this_post():

                successful = delete_post(post_id)

                if successful:
                    refresh_feed()

            delete_button.configure(
                command=delete_this_post
            )

        # -------------------- Replies --------------------

        replies = post_data.get(
            "replies",
            []
        )

        for reply in replies:

            reply_frame = ctk.CTkFrame(
                post,
                fg_color="#F7F3FF",
                corner_radius=10
            )

            reply_frame.pack(
                fill="x",
                padx=20,
                pady=(3, 5)
            )

            reply_username = ctk.CTkLabel(
                reply_frame,
                text="@" + reply["username"],
                font=("Arial", 12, "bold"),
                text_color=dark_purple
            )

            reply_username.pack(
                anchor="w",
                padx=12,
                pady=(8, 0)
            )

            reply_text = ctk.CTkLabel(
                reply_frame,
                text=reply["text"],
                font=("Arial", 13),
                text_color=dark_purple,
                wraplength=600,
                justify="left"
            )

            reply_text.pack(
                anchor="w",
                padx=12,
                pady=(2, 8)
            )

    # -------------------- Load Saved Posts --------------------

    refresh_feed()

    # -------------------- Show Page --------------------

    page.pack(
        fill="both",
        expand=True
    )

    return page
"""
Author: Laaibah Ghelani
Date: 14th August, 2026
Purpose: Academic Help page for Alaina.
This file sets up the academic help page, allowing users to ask questions and get help with their subjects.
"""

import customtkinter as ctk

from accounts import (
    get_current_user,
    load_posts,
    create_post,
    add_reply,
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


# ============================================================
# CREATE PAGE
# ============================================================

def create_page(parent):

    page = ctk.CTkFrame(
        parent,
        fg_color=bg
    )


    # ========================================================
    # ACADEMIC HELP HOME
    # ========================================================

    def show_home():

        for widget in page.winfo_children():
            widget.destroy()


        # -------------------- Title --------------------

        title = ctk.CTkLabel(
            page,
            text="Academic Help",
            font=("Arial", 30, "bold"),
            text_color=dark_purple
        )

        title.pack(
            pady=(30, 5)
        )


        # -------------------- Subtitle --------------------

        subtitle = ctk.CTkLabel(
            page,
            text="Find resources, ask questions and help each other with your subjects.",
            font=("Arial", 14),
            text_color=dark_purple
        )

        subtitle.pack(
            pady=(0, 20)
        )


        # -------------------- Subject Area --------------------

        subjects_frame = ctk.CTkScrollableFrame(
            page,
            fg_color="transparent"
        )

        subjects_frame.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=(0, 30)
        )


        # ====================================================
        # SUBJECT TILE
        # ====================================================

        def create_subject_tile(
            parent,
            row,
            column,
            icon,
            title_text,
            description,
            colour
        ):

            # Hover colours
            hover_colours = {
                pink: "#EAC5DA",
                blue: "#C2D8EC",
                green: "#C9DEC5",
                yellow: "#EBDDBB"
            }

            hover_colour = hover_colours.get(
                colour,
                "#C8B5E8"
            )


            # -------------------- Tile --------------------

            tile = ctk.CTkFrame(
                parent,
                fg_color=colour,
                corner_radius=20,
                height=190,
                cursor="hand2"
            )

            tile.grid(
                row=row,
                column=column,
                padx=10,
                pady=10,
                sticky="ew"
            )

            tile.grid_propagate(False)


            # -------------------- Open Subject --------------------

            def open_subject():

                show_subject_page(
                    title_text,
                    colour
                )


            # -------------------- Hover --------------------

            def mouse_enter(event):

                tile.configure(
                    fg_color=hover_colour
                )


            def mouse_leave(event):

                tile.configure(
                    fg_color=colour
                )


            # -------------------- Tile Events --------------------

            tile.bind(
                "<Enter>",
                mouse_enter
            )

            tile.bind(
                "<Leave>",
                mouse_leave
            )

            tile.bind(
                "<Button-1>",
                lambda event: open_subject()
            )


            # -------------------- Icon --------------------

            icon_label = ctk.CTkLabel(
                tile,
                text=icon,
                font=("Arial", 32),
                text_color=dark_purple
            )

            icon_label.pack(
                pady=(20, 5)
            )

            icon_label.bind(
                "<Enter>",
                mouse_enter
            )

            icon_label.bind(
                "<Leave>",
                mouse_leave
            )

            icon_label.bind(
                "<Button-1>",
                lambda event: open_subject()
            )


            # -------------------- Title --------------------

            title_label = ctk.CTkLabel(
                tile,
                text=title_text,
                font=("Arial", 19, "bold"),
                text_color=dark_purple
            )

            title_label.pack(
                pady=(0, 5)
            )

            title_label.bind(
                "<Enter>",
                mouse_enter
            )

            title_label.bind(
                "<Leave>",
                mouse_leave
            )

            title_label.bind(
                "<Button-1>",
                lambda event: open_subject()
            )


            # -------------------- Description --------------------

            description_label = ctk.CTkLabel(
                tile,
                text=description,
                font=("Arial", 12),
                text_color=dark_purple,
                wraplength=300,
                justify="center"
            )

            description_label.pack(
                padx=15,
                pady=(0, 20)
            )

            description_label.bind(
                "<Enter>",
                mouse_enter
            )

            description_label.bind(
                "<Leave>",
                mouse_leave
            )

            description_label.bind(
                "<Button-1>",
                lambda event: open_subject()
            )


        # ====================================================
        # GRID
        # ====================================================

        for column in range(2):

            subjects_frame.grid_columnconfigure(
                column,
                weight=1
            )


        # ====================================================
        # SUBJECTS
        # ====================================================

        create_subject_tile(
            subjects_frame,
            0,
            0,
            "📐",
            "Maths",
            "Ask questions about algebra, graphs, statistics and more.",
            pink
        )

        create_subject_tile(
            subjects_frame,
            0,
            1,
            "🧪",
            "Science",
            "Get help with biology, chemistry and physics.",
            blue
        )

        create_subject_tile(
            subjects_frame,
            1,
            0,
            "📖",
            "English",
            "Discuss texts, essays, writing and reading.",
            green
        )

        create_subject_tile(
            subjects_frame,
            1,
            1,
            "💻",
            "Digital Tech",
            "Get help with coding, projects and technology.",
            yellow
        )

        create_subject_tile(
            subjects_frame,
            2,
            0,
            "🌏",
            "Social Sciences",
            "History, geography and social studies help.",
            blue
        )

        create_subject_tile(
            subjects_frame,
            2,
            1,
            "📚",
            "Other",
            "Ask questions about other subjects or general study.",
            pink
        )


    # ============================================================
    # SUBJECT PAGE
    # ============================================================

    def show_subject_page(subject, subject_colour):

        for widget in page.winfo_children():
            widget.destroy()


        # ========================================================
        # BACK BUTTON
        # ========================================================

        back_button = ctk.CTkButton(
            page,
            text="← Back",
            width=80,
            height=35,
            corner_radius=10,
            fg_color=purple,
            hover_color="#57399A",
            command=show_home
        )

        back_button.pack(
            anchor="w",
            padx=40,
            pady=(20, 0)
        )


        # ========================================================
        # TITLE
        # ========================================================

        title = ctk.CTkLabel(
            page,
            text=subject,
            font=("Arial", 30, "bold"),
            text_color=dark_purple
        )

        title.pack(
            pady=(5, 2)
        )


        subtitle = ctk.CTkLabel(
            page,
            text="Ask a question or help someone else find an answer.",
            font=("Arial", 14),
            text_color=dark_purple
        )

        subtitle.pack(
            pady=(0, 15)
        )


        # ========================================================
        # QUESTION BOX
        # ========================================================

        question_box = ctk.CTkFrame(
            page,
            fg_color="#F7F3FF",
            corner_radius=18
        )

        question_box.pack(
            fill="x",
            padx=40,
            pady=(0, 15)
        )


        question_title = ctk.CTkLabel(
            question_box,
            text="Ask a question",
            font=("Arial", 18, "bold"),
            text_color=dark_purple
        )

        question_title.pack(
            anchor="w",
            padx=20,
            pady=(15, 8)
        )


        question_entry = ctk.CTkTextbox(
            question_box,
            height=70,
            corner_radius=12,
            fg_color="white",
            text_color=dark_purple,
            font=("Arial", 14)
        )

        question_entry.pack(
            fill="x",
            padx=20,
            pady=(0, 10)
        )


        # -------------------- Post Button --------------------

        post_button = ctk.CTkButton(
            question_box,
            text="Post question",
            fg_color=purple,
            hover_color="#57399A",
            corner_radius=10
        )

        post_button.pack(
            anchor="e",
            padx=20,
            pady=(0, 15)
        )


        # ========================================================
        # FEED
        # ========================================================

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


        # ========================================================
        # MAKE QUESTION
        # ========================================================

        def make_question():

            text = question_entry.get(
                "1.0",
                "end"
            ).strip()

            # Don't allow empty questions
            if text == "":
                return


            # Save question WITH subject
            successful = create_post(
                text,
                subject
            )


            if successful:

                question_entry.delete(
                    "1.0",
                    "end"
                )

                refresh_feed()


        post_button.configure(
            command=make_question
        )


        # ========================================================
        # REFRESH FEED
        # ========================================================

        def refresh_feed():

            for widget in feed.winfo_children():
                widget.destroy()


            # Load all posts
            all_posts = load_posts()


            # Only show posts belonging to this subject
            posts = [
                post
                for post in all_posts
                if post.get("subject") == subject
            ]


            # -------------------- No Questions --------------------

            if not posts:

                empty_label = ctk.CTkLabel(
                    feed,
                    text="No questions yet. Be the first to ask!",
                    font=("Arial", 15),
                    text_color=dark_purple
                )

                empty_label.pack(
                    pady=30
                )

                return


            # -------------------- Newest First --------------------

            for post in reversed(posts):

                add_question(
                    post
                )


        # ========================================================
        # ADD QUESTION
        # ========================================================

        def add_question(post_data):

            post_id = post_data["id"]
            username = post_data["username"]
            text = post_data["text"]


            # -------------------- Colour --------------------

            colours = [
                pink,
                blue,
                green,
                yellow
            ]

            colour = colours[
                (post_id - 1) % len(colours)
            ]


            # ====================================================
            # QUESTION FRAME
            # ====================================================

            question = ctk.CTkFrame(
                feed,
                fg_color=colour,
                corner_radius=18
            )

            question.pack(
                fill="x",
                pady=7
            )


            # -------------------- QUESTION --------------------

            question_label = ctk.CTkLabel(
                question,
                text="QUESTION",
                font=("Arial", 11, "bold"),
                text_color=purple
            )

            question_label.pack(
                anchor="w",
                padx=20,
                pady=(15, 2)
            )


            # -------------------- Username --------------------

            username_label = ctk.CTkLabel(
                question,
                text="@" + username,
                font=("Arial", 13, "bold"),
                text_color=dark_purple
            )

            username_label.pack(
                anchor="w",
                padx=20,
                pady=(0, 5)
            )


            # -------------------- Question --------------------

            text_label = ctk.CTkLabel(
                question,
                text=text,
                font=("Arial", 15),
                text_color=dark_purple,
                wraplength=700,
                justify="left"
            )

            text_label.pack(
                anchor="w",
                padx=20,
                pady=(0, 12)
            )


            # ====================================================
            # BUTTONS
            # ====================================================

            buttons = ctk.CTkFrame(
                question,
                fg_color="transparent"
            )

            buttons.pack(
                anchor="w",
                padx=15,
                pady=(0, 5)
            )


            # ====================================================
            # ANSWER BUTTON
            # ====================================================

            answer_button = ctk.CTkButton(
                buttons,
                text="💬 Answer",
                width=90,
                height=30,
                fg_color="transparent",
                hover_color="#FFFFFF",
                text_color=dark_purple
            )

            answer_button.pack(
                side="left",
                padx=5
            )


            # ====================================================
            # ANSWER BOX
            # ====================================================

            def show_answer_box():

                if hasattr(
                    question,
                    "answer_box"
                ):
                    return


                answer_box = ctk.CTkFrame(
                    question,
                    fg_color="#F7F3FF",
                    corner_radius=12
                )

                answer_box.pack(
                    fill="x",
                    padx=15,
                    pady=(0, 10)
                )

                question.answer_box = answer_box


                answer_entry = ctk.CTkEntry(
                    answer_box,
                    placeholder_text="Write an answer anonymously...",
                    height=38,
                    corner_radius=10,
                    fg_color="white",
                    text_color=dark_purple
                )

                answer_entry.pack(
                    side="left",
                    fill="x",
                    expand=True,
                    padx=(10, 5),
                    pady=10
                )


                # -------------------- Send --------------------

                send_button = ctk.CTkButton(
                    answer_box,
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


                # -------------------- Send Answer --------------------

                def send_answer():

                    answer = answer_entry.get().strip()


                    if answer == "":
                        return


                    successful = add_reply(
                        post_id,
                        answer
                    )


                    if successful:

                        refresh_feed()


                send_button.configure(
                    command=send_answer
                )

                answer_entry.focus()


            answer_button.configure(
                command=show_answer_box
            )


            # ====================================================
            # DELETE BUTTON
            # ====================================================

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


                def delete_question():

                    successful = delete_post(
                        post_id
                    )


                    if successful:

                        refresh_feed()


                delete_button.configure(
                    command=delete_question
                )


            # ====================================================
            # ANSWERS
            # ====================================================

            replies = post_data.get(
                "replies",
                []
            )


            if replies:

                answers_title = ctk.CTkLabel(
                    question,
                    text="ANSWERS",
                    font=("Arial", 11, "bold"),
                    text_color=purple
                )

                answers_title.pack(
                    anchor="w",
                    padx=20,
                    pady=(5, 3)
                )


            # -------------------- Display Answers --------------------

            for reply in replies:

                answer_frame = ctk.CTkFrame(
                    question,
                    fg_color="#F7F3FF",
                    corner_radius=10
                )

                answer_frame.pack(
                    fill="x",
                    padx=20,
                    pady=(3, 5)
                )


                answer_username = ctk.CTkLabel(
                    answer_frame,
                    text="@" + reply["username"],
                    font=("Arial", 12, "bold"),
                    text_color=dark_purple
                )

                answer_username.pack(
                    anchor="w",
                    padx=12,
                    pady=(8, 0)
                )


                answer_text = ctk.CTkLabel(
                    answer_frame,
                    text=reply["text"],
                    font=("Arial", 13),
                    text_color=dark_purple,
                    wraplength=650,
                    justify="left"
                )

                answer_text.pack(
                    anchor="w",
                    padx=12,
                    pady=(2, 8)
                )


        # ========================================================
        # LOAD QUESTIONS
        # ========================================================

        refresh_feed()


    # ============================================================
    # START PAGE
    # ============================================================

    show_home()


    page.pack(
        fill="both",
        expand=True
    )


    return page
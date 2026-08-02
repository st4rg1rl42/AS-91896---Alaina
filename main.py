"""
Alaina
Author: Laaibah Ghelani
Date: 20th June, 2026

Purpose: A student support application that helps high school students
access study tips, wellbeing resources, social advice and career
guidance.

Version: 0.0.1
"""

import tkinter as tk
from tkinter import messagebox
import tkinter.font as tkfont

# =========================
# Constants
# =========================

WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 500

BACKGROUND = "#F5F0FF"     
PRIMARY = "#6C4AB6"
SECONDARY = "#9D8DF1"
BUTTON = "#8A6EDB"
BUTTON_HOVER = "#7455C7"
TEXT = "#2E234D"          
WHITE = "#FFFFFF"

TITLE_FONT = ("Times New Roman", 30, "bold") #Century Gothic
HEADING_FONT = ("Times New Roman", 16, "bold") #Comic Sans MS
TEXT_FONT = ("Segoe UI", 12)

# =========================
# Functions
# =========================

def get_started(): # Runs when the Get Started button is clicked
    messagebox.showinfo(
        "Alaina",
        "Welcome!"
    )


def show_about():# Displays information about the application
    messagebox.showinfo(
        "About",
        "Alaina\n\n"
        "Created for Digital Technologies.\n\n"
        "Helping students navigate life."
    )


# =========================
# Main Window
# =========================

window = tk.Tk()
window.title("Alaina")
window.geometry("1000x500")
window.configure(bg=BACKGROUND)
window.resizable(False, False)

# =========================
# Menu Bar
# =========================

menu_bar = tk.Menu(
    window,
    bg="#6C4AB6",
    fg="white",
    activebackground="#9D
    8DF1",
    activeforeground="white")

file_menu = tk.Menu(
    menu_bar,
    tearoff=0,
    bg="#F5F0FF",
    fg="#33244A",
    activebackground="#9D8DF1",
    activeforeground="white")
file_menu.add_command(label="Exit", command=window.destroy)

help_menu = tk.Menu(
    menu_bar,
    tearoff=0,
    bg="#F5F0FF",
    fg="#33244A",
    activebackground="#9D8DF1",
    activeforeground="white")
help_menu.add_command(label="About", command=show_about)

menu_bar.add_cascade(label="File", menu=file_menu)
menu_bar.add_cascade(label="Help", menu=help_menu)

window.config(menu=menu_bar)

# =========================
# Title
# =========================

title_label = tk.Label(
    window,
    text="Alaina",
    font=TITLE_FONT,
    bg=BACKGROUND,
    fg=PRIMARY
)
title_label.pack(pady=(40, 10))

subtitle = tk.Label(
    window,
    text="Navigate school with confidence.",
    font=("Segoe UI", 14),
    bg=BACKGROUND,
    fg="gray30"
)
subtitle.pack()

# =========================
# Get Started Button
# =========================

start_button = tk.Button(
    window,
    text="Get Started",
    font=("Segoe UI", 14, "bold"),
    bg=BUTTON,
    fg="white",
    width=18,
    height=2,
    relief="flat",
    command=get_started
)
start_button.pack(pady=40)

# =========================
# Features Section
# =========================

features_frame = tk.Frame(window, bg=BACKGROUND)
features_frame.pack()

study = tk.Label(
    features_frame,
    text="Study",
    font=HEADING_FONT,
    bg=BACKGROUND,
    fg=PRIMARY,
    width=15
)
study.grid(row=0, column=0, padx=15)

wellbeing = tk.Label(
    features_frame,
    text="Wellbeing",
    font=HEADING_FONT,
    bg=BACKGROUND,
    fg=PRIMARY,
    width=15
)
wellbeing.grid(row=0, column=1, padx=15)

social = tk.Label(
    features_frame,
    text="Social",
    font=HEADING_FONT,
    bg=BACKGROUND,
    fg=PRIMARY,
    width=15
)
social.grid(row=0, column=2, padx=15)

career = tk.Label(
    features_frame,
    text="Careers",
    font=HEADING_FONT,
    bg=BACKGROUND,
    fg=PRIMARY,
    width=15
)
career.grid(row=0, column=3, padx=15)

# =========================
# Footer
# =========================

footer = tk.Label(
    window,
    text="Designed using real student survey feedback.",
    font=("Segoe UI", 10),
    bg=BACKGROUND,
    fg="gray50"
)
footer.pack(side="bottom", pady=25)

# =========================
# Run Program
# =========================

window.mainloop()
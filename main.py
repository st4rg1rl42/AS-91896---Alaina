import customtkinter as ctk
import importlib
import subprocess
import sys

import navbar
import home
import discussions
import academic
import advice
import support

from accounts import logout_user


# -------------------- Colours --------------------

bg = "#D6C3FC"
purple = "#6C4AB6"


# -------------------- Window Setup --------------------

ctk.set_appearance_mode("light")

window = ctk.CTk()

window.title("Alaina")
window.geometry("900x600")
window.minsize(700, 500)

window.configure(
    fg_color=bg
)


# -------------------- Page Container --------------------

page_container = ctk.CTkFrame(
    window,
    fg_color=bg
)

page_container.pack(
    fill="both",
    expand=True
)


# -------------------- Current Page --------------------

current_page = None


# -------------------- Change Page --------------------

def navigate(page_name):
    """Change the page shown underneath the navbar."""

    global current_page

    # Remove the current page
    if current_page is not None:
        current_page.destroy()

    # Create the new page
    if page_name == "Home":

        current_page = home.create_page(
            page_container,
            navigate
        )

    elif page_name == "Anonymous Discussions":

        current_page = discussions.create_page(
            page_container
        )

    elif page_name == "Academic Help":

        current_page = academic.create_page(
            page_container
        )

    elif page_name == "Life & Social Advice":

        current_page = advice.create_page(
            page_container
        )

    elif page_name == "Support & Guidance":

        current_page = support.create_page(
            page_container
        )

    elif page_name == "Profile":

        print("")

    elif page_name == "Settings":

        print("")


# -------------------- Logout --------------------

def logout():
    """Log out and return to the login page."""

    logout_user()

    window.destroy()

    subprocess.Popen(
        [sys.executable, "login.py"]
    )

# -------------------- Navigation Bar --------------------

navbar.create_navbar(
    window,
    navigate,
    logout
)


# -------------------- Start on Home --------------------

navigate("Home")


# -------------------- Start Program --------------------

window.mainloop()
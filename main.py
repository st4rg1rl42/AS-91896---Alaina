"""
Author: Laaibah Ghelani
Date: 14th August, 2026
Purpose: Main file for Alaina. 
This file sets up the main window, navigation bar, and handles page navigation.
"""




import customtkinter as ctk
import navbar
import home
import discussions
import academic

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

    elif page_name == "Discussions & Advice":

        current_page = discussions.create_page(
            page_container
        )

    elif page_name == "Study":

        current_page = academic.create_page(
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

    import login


# -------------------- Navigation Bar --------------------

navbar.create_navbar(
    window,
    navigate,
    logout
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


# -------------------- Start on Home --------------------

navigate("Home")


# -------------------- Start Program --------------------

window.mainloop()
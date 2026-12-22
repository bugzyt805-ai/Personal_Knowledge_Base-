import tkinter as tk

# Main Window
root = tk.Tk()

root.title("Personal Knowledge Base")
root.geometry("1000x600")
root.configure(bg="#1e1e2e")

# Sidebar
sidebar = tk.Frame(
    root,
    bg="#29293b",
    width=220
)

sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# Application Title
title = tk.Label(
    sidebar,
    text="My Knowledge",
    bg="#29293b",
    fg="white",
    font=("Arial", 18, "bold")
)

title.pack(pady=30)

# Navigation Functions
def show_dashboard():
    welcome_label.config(
        text="Welcome to your Knowledge Base!"
    )
def show_notes():
    welcome_label.config(
        text="Your Notes"
    )
def show_code():
    welcome_label.config(
        text="Your Code Snippets"
    )
def show_favorites():
    welcome_label.config(
        text="Your Favorite Notes"
    )

# Navigation Buttons
dashboard_btn = tk.Button(
    sidebar,
    text="Dashboard",
    bg="#29293b",
    fg="white",
    font=("Arial", 12),
    relief="flat",
    command=show_dashboard
)
dashboard_btn.pack(fill="x", padx=15, pady=5)

notes_btn = tk.Button(
    sidebar,
    text="Notes",
    bg="#29293b",
    fg="white",
    font=("Arial", 12),
    relief="flat",
    command=show_notes
)
notes_btn.pack(fill="x", padx=15, pady=5)

code_btn = tk.Button(
    sidebar,
    text="Code Snippets",
    bg="#29293b",
    fg="white",
    font=("Arial", 12),
    relief="flat",
    command=show_code
)
code_btn.pack(fill="x", padx=15, pady=5)

favorites_btn = tk.Button(
    sidebar,
    text="Favorites",
    bg="#29293b",
    fg="white",
    font=("Arial", 12),
    relief="flat",
    command=show_favorites
)
favorites_btn.pack(fill="x", padx=15, pady=5)

# Main Workspace
workspace = tk.Frame(
    root,
    bg="#1e1e2e"
)

workspace.pack(side="right", fill="both", expand=True)

# Welcome Message
welcome_label = tk.Label(
    workspace,
    text="Welcome to your Knowledge Base!",
    bg="#1e1e2e",
    fg="white",
    font=("Arial", 22, "bold")
)

welcome_label.pack(pady=40)

# Notes Text Area
notes_area = tk.Text(
    workspace,
    width=60,
    height=15
)

notes_area.pack(pady=20)
# Run Application
root.mainloop()

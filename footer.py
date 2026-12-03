import tkinter as tk

class Footer:
    def __init__(self, root):
        self.root = root

    # Membuat footer
    def buat_footer(self):
        tk.Label(
            self.root,
            text="KEYNOTE",
            font=("Arial", 9),
            fg="#94785F", bg="#F4EBDD"
        ).pack(pady=10)
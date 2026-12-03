import tkinter as tk

BG = "#F4EBDD"
MOCHA = "#A78365"
BROWN = "#594536"
SUBTEXT = "#94785F"


class Header:
    def __init__(self, root):
        self.root = root

    # Membuat header
    def buat_header(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=45, pady=(20, 10))

        kiri = tk.Frame(header, bg=BG)
        kiri.pack(side="left")

        tk.Label(
            kiri, text="KEYNOTE",
            font=("Georgia", 27, "bold"),
            fg=BROWN, bg=BG
        ).pack(anchor="w")

        tk.Label(
            kiri,
            text="Express Your Melody With the Virtual Piano.",
            font=("Arial", 9, "bold"),
            fg=SUBTEXT, bg=BG
        ).pack(anchor="w")

        tk.Label(
            header, text="♫",
            font=("Georgia", 35),
            fg=MOCHA, bg=BG
        ).pack(side="right", padx=15)
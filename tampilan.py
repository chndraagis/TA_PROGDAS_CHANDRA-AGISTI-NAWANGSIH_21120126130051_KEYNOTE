
import tkinter as tk
from piano import Piano

# Warna aplikasi
BG = "#F4EBDD"
PANEL = "#FFFDF8"
MOCHA = "#A78365"
BROWN = "#594536"
SUBTEXT = "#94785F"
WHITE_KEY = "#FAF6EE"
PRESSED = "#D9BFA5"

# Nama 7 nada utama
NOTES = ["C", "D", "E", "F", "G", "A", "B"]


class Tampilan:
    def __init__(self, root, aplikasi):
        self.root = root
        self.aplikasi = aplikasi

        # Menyimpan data tuts piano
        self.white_keys = []

    # Membuat tampilan utama
    def buat_tampilan(self):
        main = tk.Frame(
            self.root,
            bg=PANEL,
            padx=25,
            pady=20
        )
        main.pack(fill="both", expand=True, padx=45, pady=5)

        tk.Label(
            main,
            text="Lets play some simple melody!",
            font=("Georgia", 21, "bold"),
            fg=BROWN,
            bg=PANEL
        ).pack(anchor="w")

        tk.Label(
            main,
            text="Choose any notes and start playing your melody.",
            font=("Arial", 10),
            fg=SUBTEXT,
            bg=PANEL
        ).pack(anchor="w", pady=(4, 12))

        # Status audio
        status_text = (
            "● Audio ready"
            if self.aplikasi.audio_ready
            else "● Audio unavailable"
        )

        self.aplikasi.status = tk.Label(
            main,
            text=status_text,
            font=("Arial", 9, "bold"),
            fg=MOCHA,
            bg=PANEL
        )
        self.aplikasi.status.pack(anchor="w", pady=(0, 8))

        # Tempat menggambar piano
        self.aplikasi.canvas = tk.Canvas(
            main,
            width=850,
            height=215,
            bg="#EDE2D2",
            highlightthickness=0
        )
        self.aplikasi.canvas.pack(pady=5)
        self.aplikasi.piano = Piano(self.root, self.aplikasi)
        self.aplikasi.white_keys = self.aplikasi.piano.white_keys

        tk.Label(
            main,
            text="TIP  •  Play using your keyboard.\n"
                 "       •  Z-M: C4-B4, A-J: C5-B5, Q-U: C6-B6",
            font=("Arial", 9),
            fg=SUBTEXT,
            bg=PANEL
        ).pack(anchor="w", pady=(8, 0))


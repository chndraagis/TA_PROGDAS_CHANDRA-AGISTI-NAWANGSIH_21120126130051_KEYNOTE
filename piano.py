
import tkinter as tk

# Warna dan nama nada
WHITE_KEY = "#FAF6EE"
BROWN = "#594536"
NOTES = ["C", "D", "E", "F", "G", "A", "B"]


class Piano:
    def __init__(self, root, aplikasi):
        self.root = root
        self.aplikasi = aplikasi
        self.white_keys = []

        # Membuat tuts piano
        self.gambar_piano()

    # Membuat tuts piano
    def gambar_piano(self):
        lebar = 105
        tinggi = 55
        jarak = 8
        mulai_x = 42
        mulai_y = 12

        for i in range(21):
            baris = i // 7
            kolom = i % 7

            x1 = mulai_x + kolom * (lebar + jarak)
            y1 = mulai_y + baris * (tinggi + jarak)

            x2 = x1 + lebar
            y2 = y1 + tinggi

            nama = NOTES[i % 7]
            oktaf = 4 + baris

            key_id = self.aplikasi.canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=WHITE_KEY,
                outline="#D1BFA9",
                width=2
            )

            self.aplikasi.canvas.create_text(
                (x1 + x2) / 2,
                (y1 + y2) / 2,
                text=f"{nama}{oktaf}",
                fill=BROWN,
                font=("Georgia", 13, "bold")
            )

            self.white_keys.append({
                "note": i,
                "x1": x1,
                "x2": x2,
                "y1": y1,
                "y2": y2,
                "id": key_id
            })

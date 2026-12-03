
import tkinter as tk
from pathlib import Path
import pygame

# Warna aplikasi
BG = "#F4EBDD"
PANEL = "#FFFDF8"
MOCHA = "#A78365"
BROWN = "#594536"
SUBTEXT = "#94785F"
WHITE_KEY = "#FAF6EE"
PRESSED = "#D9BFA5"

# Lokasi folder suara piano
ASSET_DIR = Path(__file__).parent / "assets" / "piano"

# Nama 7 nada utama
NOTES = ["C", "D", "E", "F", "G", "A", "B"]


class Keynote:
    def __init__(self, root):
        self.root = root
        self.root.title("KEYNOTE - Virtual Piano")
        self.root.geometry("1000x650")
        self.root.resizable(True, True)
        self.root.configure(bg=BG)

        # Menyimpan data tuts dan suara
        self.sounds = {}
        self.active_keys = set()
        self.white_keys = []
        self.audio_ready = False

        # Tombol keyboard untuk memainkan piano
        self.keyboard = {
            "z": 0, "x": 1, "c": 2, "v": 3,
            "b": 4, "n": 5, "m": 6,

            "a": 7, "s": 8, "d": 9, "f": 10,
            "g": 11, "h": 12, "j": 13,

            "q": 14, "w": 15, "e": 16, "r": 17,
            "t": 18, "y": 19, "u": 20
        }

        self.mulai_audio()
        self.buat_header()
        self.buat_tampilan()
        self.buat_footer()

        # Menghubungkan keyboard dengan piano
        self.root.bind_all("<KeyPress>", self.tekan_keyboard)
        self.root.bind_all("<KeyRelease>", self.lepas_keyboard)

    # Memulai audio
    def mulai_audio(self):
        try:
            pygame.mixer.init()
            pygame.mixer.set_num_channels(32)
            self.audio_ready = True
        except pygame.error:
            self.audio_ready = False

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

    # Membuat tampilan utama
    def buat_tampilan(self):
        main = tk.Frame(
            self.root, bg=PANEL,
            padx=25, pady=20
        )
        main.pack(fill="both", expand=True, padx=45, pady=5)

        tk.Label(
            main,
            text="Lets play some simple melody!",
            font=("Georgia", 21, "bold"),
            fg=BROWN, bg=PANEL
        ).pack(anchor="w")

        tk.Label(
            main,
            text="Choose any notes and start playing your melody.",
            font=("Arial", 10),
            fg=SUBTEXT, bg=PANEL
        ).pack(anchor="w", pady=(4, 12))

        # Status audio
        status_text = (
            "● Audio ready"
            if self.audio_ready
            else "● Audio unavailable"
        )

        self.status = tk.Label(
            main, text=status_text,
            font=("Arial", 9, "bold"),
            fg=MOCHA, bg=PANEL
        )
        self.status.pack(anchor="w", pady=(0, 8))

        # Tempat menggambar piano
        self.canvas = tk.Canvas(
            main, width=850, height=215,
            bg="#EDE2D2",
            highlightthickness=0
        )
        self.canvas.pack(pady=5)

        self.gambar_piano()

        # Menghubungkan mouse dengan piano
        self.canvas.bind("<Button-1>", self.klik_piano)

        tk.Label(
            main,
            text="TIP  •  Play using your mouse or keyboard.\n"
                 "       •  Z-M: C4-B4, A-J: C5-B5, Q-U: C6-B6",
            font=("Arial", 9),
            fg=SUBTEXT, bg=PANEL
        ).pack(anchor="w", pady=(8, 0))

    # Membuat footer
    def buat_footer(self):
        tk.Label(
            self.root,
            text="KEYNOTE  •  Created by Chandra using Python",
            font=("Arial", 9),
            fg=SUBTEXT, bg=BG
        ).pack(pady=10)

    # Menggambar 21 tuts putih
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

            key_id = self.canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=WHITE_KEY,
                outline="#D1BFA9",
                width=2
            )

            self.canvas.create_text(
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

    # Memainkan suara piano
    def mainkan_nada(self, nada):
        if not self.audio_ready:
            self.status.config(text="Audio unavailable")
            return

        nama = NOTES[nada % 7]
        oktaf = 4 + nada // 7

        nama_file = f"INSPiano_Vel03_{nama}{oktaf}_01.ogg"
        lokasi_file = ASSET_DIR / nama_file

        if not lokasi_file.exists():
            self.status.config(
                text=f"Sound file not found: {nama_file}"
            )
            return

        try:
            if nada not in self.sounds:
                self.sounds[nada] = pygame.mixer.Sound(
                    str(lokasi_file)
                )

            self.sounds[nada].play()
            self.status.config(
                text=f"♫ Notes you Play: {nama}{oktaf}"
            )

        except pygame.error:
            self.status.config(text="Cannot play audio")

    # Mengubah warna tuts
    def ubah_warna(self, nada, ditekan):
        for key in self.white_keys:
            if key["note"] == nada:
                warna = PRESSED if ditekan else WHITE_KEY

                self.canvas.itemconfig(
                    key["id"], fill=warna
                )
                break

    # Ketika tombol keyboard ditekan
    def tekan_keyboard(self, event):
        tombol = event.char.lower() if event.char else ""

        if tombol not in self.keyboard:
            return

        if tombol in self.active_keys:
            return

        self.active_keys.add(tombol)

        nada = self.keyboard[tombol]

        self.mainkan_nada(nada)
        self.ubah_warna(nada, True)

    # Ketika tombol keyboard dilepas
    def lepas_keyboard(self, event):
        tombol = event.char.lower() if event.char else ""

        if tombol not in self.keyboard:
            return

        self.active_keys.discard(tombol)

        nada = self.keyboard[tombol]
        self.ubah_warna(nada, False)

    # Ketika tuts piano diklik menggunakan mouse
    def klik_piano(self, event):
        for key in self.white_keys:
            if (
                key["x1"] <= event.x <= key["x2"]
                and key["y1"] <= event.y <= key["y2"]
            ):
                nada = key["note"]

                self.mainkan_nada(nada)
                self.ubah_warna(nada, True)

                # Mengembalikan warna setelah 120 milidetik
                self.root.after(
                    120,
                    lambda: self.ubah_warna(nada, False)
                )
                return


# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = Keynote(root)
    root.mainloop()

import tkinter as tk
from pathlib import Path
import pygame

#variabel warna aplikasi
BG = "#F4EBDD"
PANEL = "#FFFDF8"
MOCHA = "#A78365"
BROWN = "#594536"
SUBTEXT = "#94785F"
WHITE_KEY = "#FAF6EE"
PRESSED = "#D9BFA5"

#akses file suara piano
ASSET_DIR = Path(__file__).parent / "assets" / "piano"
#nama notes nya, array 0,1,2,3,4,5,6,7,8,9,10
NOTES = ["C", "C#", "D", "D#", "E", "F",
         "F#", "G", "G#", "A", "A#", "B"]
#use array, tanda "#" naik setengah nada untuk tuts hitam
WHITE_NOTES = [0, 2, 4, 5, 7, 9, 11]
BLACK_NOTES = [1, 3, 6, 8, 10]


class Keynote:
    def __init__(self, root):
        self.root = root
        self.root.title("KEYNOTE - Virtual Piano")
        self.root.geometry("1000x650")
        self.root.resizable(True, True)
        self.root.configure(bg=BG)

        self.sounds = {}
        self.active_keys = set()
        self.white_keys = []
        self.black_keys = []
        self.audio_ready = False

        #map keyboard
        self.keyboard = {
            "z": 0, "1": 1, "x": 2, "2": 3, "c": 4,
            "v": 5, "3": 6, "b": 7, "4": 8, "n": 9,
            "5": 10, "m": 11,
            "a": 12, "6": 13, "s": 14, "7": 15,
            "d": 16, "f": 17, "8": 18, "g": 19,
            "9": 20, "h": 21, "0": 22, "j": 23,
            "q": 24, "-": 25, "w": 26, "=": 27,
            "e": 28, "r": 29, "[": 30, "t": 31,
            "]": 32, "y": 33, ";": 34, "u": 35
        }

        self.mulai_audio()
        self.buat_header()
        self.buat_tampilan()
        self.buat_footer()

        #agar keyboard bisa dipencet untuk mengeluarkan suara piano
        self.root.bind_all("<KeyPress>", self.tekan_keyboard)
        self.root.bind_all("<KeyRelease>", self.lepas_keyboard)

    #untuk memulai audio, jika tidak bisa maka akan menampilkan "Audio unavailable"
    def mulai_audio(self):
        try:
            pygame.mixer.init(frequency=44100, size=-16, channels=1, buffer=512)
            self.audio_ready = True
        except pygame.error:
            self.audio_ready = False

    #bagian pembuatan header apk
    def buat_header(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=45, pady=(20, 10))

        kiri = tk.Frame(header, bg=BG)
        kiri.pack(side="left")
        tk.Label(kiri, text="KEYNOTE", font=("Georgia", 27, "bold"),
                 fg=BROWN, bg=BG).pack(anchor="w")
        tk.Label(kiri, text="Express Your Melody With the Virtual Piano.",
                 font=("Arial", 9, "bold"), fg=SUBTEXT, bg=BG).pack(anchor="w")
        tk.Label(header, text="♫", font=("Georgia", 35),
                 fg=MOCHA, bg=BG).pack(side="right", padx=15)

    #bagian pembuatan tampilan utama
    def buat_tampilan(self):
        main = tk.Frame(self.root, bg=PANEL, padx=25, pady=20)
        main.pack(fill="both", expand=True, padx=45, pady=5)

        tk.Label(main, text="Lets play some simple melody!",
                 font=("Georgia", 21, "bold"), fg=BROWN, bg=PANEL).pack(anchor="w")
        tk.Label(main, text="Choose any notes and start playing your melody.",
                 font=("Arial", 10), fg=SUBTEXT, bg=PANEL).pack(anchor="w", pady=(4, 12))

        status_text = "● Audio ready" if self.audio_ready else "● Audio unavailable"
        self.status = tk.Label(main, text=status_text, font=("Arial", 9, "bold"),
                               fg=MOCHA, bg=PANEL)
        self.status.pack(anchor="w", pady=(0, 8))

        self.canvas = tk.Canvas(main, width=850, height=215, bg="#EDE2D2",
                                highlightthickness=0)
        self.canvas.pack(pady=5)
        self.gambar_piano()
        self.canvas.bind("<Button-1>", self.klik_piano)

        tk.Label(main,
                 text="TIP  •  You can also play using your mouse.\n       •  Z-M: C4-B4, A-J: C5-B5, Q-U: C6-B6",
                 font=("Arial", 9), fg=SUBTEXT, bg=PANEL).pack(anchor="w", pady=(8, 0))

    def buat_footer(self):
        tk.Label(self.root, text="KEYNOTE  •  Created by Chandra using Python",
                 font=("Arial", 9), fg=SUBTEXT, bg=BG).pack(pady=10)

    def kotak_bulat(self, x1, y1, x2, y2, radius, fill, outline):
        titik = [x1 + radius, y1, x2 - radius, y1, x2, y1,
                 x2, y1 + radius, x2, y2 - radius, x2, y2,
                 x2 - radius, y2, x1 + radius, y2, x1, y2,
                 x1, y2 - radius, x1, y1 + radius, x1, y1]
        return self.canvas.create_polygon(titik, smooth=True, splinesteps=20,
                                          fill=fill, outline=outline, width=1)

    def gambar_piano(self):
        lebar_putih = 38
        tinggi_putih = 190
        lebar_hitam = 23
        tinggi_hitam = 115
        mulai_x = (850 - 21 * lebar_putih) / 2

        # Menggambar 21 tuts putih
        for i in range(21):
            nada = (i // 7) * 12 + WHITE_NOTES[i % 7]
            x1 = mulai_x + i * lebar_putih
            x2 = x1 + lebar_putih

            self.kotak_bulat(x1 + 2, 8, x2 + 2, tinggi_putih + 2,
                             7, "#D5C6B5", "#D5C6B5")
            key_id = self.kotak_bulat(x1, 5, x2, tinggi_putih,
                                      7, WHITE_KEY, "#D1BFA9")
            self.canvas.create_text((x1 + x2) / 2, tinggi_putih - 17,
                                    text=NOTES[nada % 12], fill=SUBTEXT,
                                    font=("Arial", 8, "bold"))
            self.white_keys.append({"note": nada, "x1": x1, "x2": x2,
                                    "y1": 5, "y2": tinggi_putih, "id": key_id})

        # Menggambar 15 tuts hitam
        for oktaf in range(3):
            for nada_hitam in BLACK_NOTES:
                nada = oktaf * 12 + nada_hitam
                jumlah_putih = sum(1 for n in range(nada)
                                   if n % 12 in WHITE_NOTES)
                x1 = mulai_x + jumlah_putih * lebar_putih - lebar_hitam / 2
                x2 = x1 + lebar_hitam
                key_id = self.kotak_bulat(x1, 5, x2, tinggi_hitam,
                                          6, BROWN, BROWN)
                self.black_keys.append({"note": nada, "x1": x1, "x2": x2,
                                        "y1": 5, "y2": tinggi_hitam, "id": key_id})

    def mainkan_nada(self, nada):
        if not self.audio_ready:
            self.status.config(text="Audio unavailable")
            return

        nama = NOTES[nada % 12]
        oktaf = 4 + nada // 12
        nama_file = f"INSPiano_Vel03_{nama.replace('#', 's')}{oktaf}_01.ogg"
        lokasi_file = ASSET_DIR / nama_file

        if not lokasi_file.exists():
            self.status.config(text=f"Sound file not found: {nama_file}")
            return

        try:
            if nada not in self.sounds:
                self.sounds[nada] = pygame.mixer.Sound(str(lokasi_file))
            self.sounds[nada].play()
            self.status.config(text=f"♫ Notes you Play: {nama}{oktaf}")
        except pygame.error:
            self.status.config(text="Cannot play audio")

    def ubah_warna(self, nada, ditekan):
        for key in self.white_keys + self.black_keys:
            if key["note"] == nada:
                if key in self.white_keys:
                    warna = PRESSED if ditekan else WHITE_KEY
                else:
                    warna = MOCHA if ditekan else BROWN
                self.canvas.itemconfig(key["id"], fill=warna)
                break

    def tekan_keyboard(self, event):
        # event.char digunakan agar tombol seperti [, ], dan ; terbaca benar
        tombol = event.char.lower() if event.char else ""
        if tombol not in self.keyboard or tombol in self.active_keys:
            return

        self.active_keys.add(tombol)
        nada = self.keyboard[tombol]
        self.mainkan_nada(nada)
        self.ubah_warna(nada, True)

    def lepas_keyboard(self, event):
        tombol = event.char.lower() if event.char else ""
        if tombol not in self.keyboard:
            return

        self.active_keys.discard(tombol)
        self.ubah_warna(self.keyboard[tombol], False)

    def klik_piano(self, event):
        # Periksa tuts hitam lebih dahulu agar tidak tertutup tuts putih
        for daftar_tuts in (self.black_keys, self.white_keys):
            for key in daftar_tuts:
                if (key["x1"] <= event.x <= key["x2"] and
                        key["y1"] <= event.y <= key["y2"]):
                    nada = key["note"]
                    self.mainkan_nada(nada)
                    warna_tekan = MOCHA if daftar_tuts is self.black_keys else PRESSED
                    warna_normal = BROWN if daftar_tuts is self.black_keys else WHITE_KEY
                    self.canvas.itemconfig(key["id"], fill=warna_tekan)
                    self.root.after(120, lambda item=key["id"], warna=warna_normal:
                                    self.canvas.itemconfig(item, fill=warna))
                    return


if __name__ == "__main__":
    root = tk.Tk()
    app = Keynote(root)
    root.mainloop()

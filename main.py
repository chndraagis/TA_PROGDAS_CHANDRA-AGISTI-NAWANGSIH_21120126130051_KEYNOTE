
import tkinter as tk
from pathlib import Path
import pygame

from parent import AplikasiDasar
from header import Header
from tampilan import Tampilan
from piano import Piano
from footer import Footer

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


class Keynote(AplikasiDasar):
    def __init__(self, root):
        super().__init__(root)

        #dictionary untuk menyimpan suara piano
        self.sounds = {}
        self.active_keys = set()
        self.white_keys = []
        self.audio_ready = False

        #keyboard
        self.keyboard = {
            "z": 0, "x": 1, "c": 2, "v": 3,
            "b": 4, "n": 5, "m": 6,

            "a": 7, "s": 8, "d": 9, "f": 10,
            "g": 11, "h": 12, "j": 13,

            "q": 14, "w": 15, "e": 16, "r": 17,
            "t": 18, "y": 19, "u": 20
        }

        self.mulai_audio()

        #panggil header
        self.header = Header(root)
        self.header.buat_header()

        #panggil bagian tampilan
        self.tampilan = Tampilan(root, self)
        self.tampilan.buat_tampilan()

        #piano
        self.piano = Piano(root, self)
        self.white_keys = self.piano.white_keys

        #panggil footer
        self.footer = Footer(root)
        self.footer.buat_footer()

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


# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = Keynote(root)
    root.mainloop()

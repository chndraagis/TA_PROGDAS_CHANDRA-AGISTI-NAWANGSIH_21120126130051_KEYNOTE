import tkinter as tk
import pygame
from pathlib import Path

#warna apk utama
BG_COLOR = "#F4EBDD"
PANEL_COLOR = "#FFFDF8"
BEIGE_COLOR = "#E5D5C2"
MOCHA_COLOR = "#A78365"
BROWN_COLOR = "#594536"
SUBTEXT_COLOR = "#94785F"
WHITE_KEY_COLOR = "#FAF6EE"
BLACK_KEY_COLOR = "#594536"
PRESSED_COLOR = "#D9BFA5"

ASSET_DIR = Path(__file__).parent / "assets" / "piano"

NOTE_NAMES = [
    "C", "C#", "D", "D#", "E", "F",
    "F#", "G", "G#", "A", "A#", "B"
]   

class KeynoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("KEYNOTE - Virtual Piano and Composer")
        self.root.geometry("1000x650")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        #audio
        self.audio_ready = False
        self.sounds = {}


        #Pencet dari keyboard   
        self.keyboard_map = {
            #oktav rendah: C4 - B4
            "z": 0, "x": 2, "c": 4, "v": 5,
            "b": 7, "n": 9, "m": 11,
            #tuts hitam rendah
            "1": 1, "2": 3, "3": 6,
            "4": 8, "5": 10,

            #oktav tengah: C5 - B5
            "a": 12, "s": 14, "d": 16, "f": 17,
            "g": 19, "h": 21, "j": 23,
            #tuts hitam tengah  
            "6": 13, "7": 15, "8": 18,
            "9": 20, "0": 22,

            #oktav tinggi: C6 - B6
            "q": 24, "w": 26, "e": 28,
            "r": 29, "t": 31, "y": 33, "u": 35,
            #tuts hitam tinggi
            "-": 25, "=": 27, "[": 30,
            "]": 32, ";": 34
        }


        self.active_keyboard_keys = set()
        try:
            pygame.mixer.init(
                frequency=44100,
                size=-16,
                channels=1,
                buffer=512
            )
            self.audio_ready = True
        except pygame.error:
            print("Audio tidak dapat diaktifkan.")

        self.create_header()
        self.create_navigation()
        self.create_main_content()
        self.create_footer()

        # Agar keyboard bisa dipencet
        self.root.bind_all("<KeyPress>", self.on_key_press)
        self.root.bind_all("<KeyRelease>", self.on_key_release)
        self.root.focus_set()

#agar kalau dipencet tutsnya bisa berubah warna
    def set_key_highlight(self, semitone, pressed):
        for key in self.white_keys:
            if key["note"] == semitone:
                color = PRESSED_COLOR if pressed else WHITE_KEY_COLOR
                self.piano_canvas.itemconfig(key["id"], fill=color)
                return

        for key in self.black_keys:
            if key["note"] == semitone:
                color = MOCHA_COLOR if pressed else BLACK_KEY_COLOR
                self.piano_canvas.itemconfig(key["id"], fill=color)
                return

    def on_key_press(self, event):
        key = event.keysym.lower()

        if key not in self.keyboard_map:
            return

        if key in self.active_keyboard_keys:
            return

        self.active_keyboard_keys.add(key)
        semitone = self.keyboard_map[key]

        self.play_note(semitone)
        self.set_key_highlight(semitone, True)

    def on_key_release(self, event):
        key = event.keysym.lower()

        if key not in self.keyboard_map:
            return

        self.active_keyboard_keys.discard(key)
        semitone = self.keyboard_map[key]

        self.set_key_highlight(semitone, False)

    #bagian atas
    def create_header(self):
        header = tk.Frame(self.root, bg=BG_COLOR)
        header.pack(fill="x", padx=45, pady=(20, 10))

        left = tk.Frame(header, bg=BG_COLOR)
        left.pack(side="left")

        tk.Label(
            left,
            text="KEYNOTE",
            font=("Georgia", 27, "bold"),
            fg=BROWN_COLOR,
            bg=BG_COLOR
        ).pack(anchor="w")

        tk.Label(
            left,
            text="YOUR LITTLE MUSIC SPACE",
            font=("Arial", 9, "bold"),
            fg=SUBTEXT_COLOR,
            bg=BG_COLOR
        ).pack(anchor="w")

        tk.Label(
            header,
            text="♫",
            font=("Georgia", 35),
            fg=MOCHA_COLOR,
            bg=BG_COLOR
        ).pack(side="right", padx=15)

    #navigasi
    def create_navigation(self):
        nav = tk.Frame(self.root, bg=BG_COLOR)
        nav.pack(fill="x", padx=45, pady=(5, 15))

        items = [
            ("♫  Piano", True),
            ("♪  Composer", False),
            ("▤  My Songs", False)
        ]

        for name, active in items:
            color = MOCHA_COLOR if active else BEIGE_COLOR
            text_color = PANEL_COLOR if active else BROWN_COLOR

            tk.Label(
                nav,
                text=name,
                font=("Arial", 10, "bold"),
                bg=color,
                fg=text_color,
                padx=20,
                pady=9
            ).pack(side="left", padx=(0, 10))

    #halaman utama
    def create_main_content(self):
        main = tk.Frame(
            self.root,
            bg=PANEL_COLOR,
            padx=25,
            pady=20
        )
        main.pack(
            fill="both",
            expand=True,
            padx=45,
            pady=5
        )

        tk.Label(
            main,
            text="Let's make music.",
            font=("Georgia", 21, "bold"),
            fg=BROWN_COLOR,
            bg=PANEL_COLOR
        ).pack(anchor="w")

        tk.Label(
            main,
            text="Choose a key and start playing your melody.",
            font=("Arial", 10),
            fg=SUBTEXT_COLOR,
            bg=PANEL_COLOR
        ).pack(anchor="w", pady=(4, 12))

        # Status audio
        self.status = tk.Label(
            main,
            text=(
                "● Audio ready"
                if self.audio_ready
                else "● Audio unavailable"
            ),
            font=("Arial", 9, "bold"),
            fg=MOCHA_COLOR,
            bg=PANEL_COLOR
        )
        self.status.pack(anchor="w", pady=(0, 8))

        #bentuk canvas pianonya
        self.piano_canvas = tk.Canvas(
            main,
            width=850,
            height=215,
            bg="#EDE2D2",
            highlightthickness=0
        )
        self.piano_canvas.pack(pady=5)

        self.draw_piano()
        self.piano_canvas.bind(
            "<Button-1>",
            self.on_piano_click
        )

        tk.Label(
            main,
            text="TIP  •  You can also play using your mouse.",
            font=("Arial", 9),
            fg=SUBTEXT_COLOR,
            bg=PANEL_COLOR
        ).pack(anchor="w", pady=(8, 0))

    #bentuk piano2
    def rounded_rectangle(
        self, canvas, x1, y1, x2, y2,
        radius, fill, outline
    ):
        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1
        ]

        return canvas.create_polygon(
            points,
            smooth=True,
            splinesteps=20,
            fill=fill,
            outline=outline,
            width=1
        )

    #bentuk piano3
    def draw_piano(self):
        canvas = self.piano_canvas

        # Ukuran tuts untuk 3 oktaf
        white_width = 38
        white_height = 190
        black_width = 23
        black_height = 115

        total_width = 21 * white_width
        start_x = (850 - total_width) / 2

        white_notes = [0, 2, 4, 5, 7, 9, 11]
        black_notes = [1, 3, 6, 8, 10]

        note_names = [
            "C", "C#", "D", "D#", "E", "F",
            "F#", "G", "G#", "A", "A#", "B"
        ]

        self.white_keys = []
        self.black_keys = []

        # Menggambar 21 tuts putih
        for i in range(21):
            octave = i // 7
            note_index = i % 7
            semitone = octave * 12 + white_notes[note_index]

            x1 = start_x + i * white_width
            x2 = x1 + white_width

            # Bayangan tuts
            self.rounded_rectangle(
                canvas,
                x1 + 2, 8,
                x2 + 2, white_height + 2,
                7, "#D5C6B5", "#D5C6B5"
            )

            key_id = self.rounded_rectangle(
                canvas,
                x1, 5,
                x2, white_height,
                7, WHITE_KEY_COLOR, "#D1BFA9"
            )

            canvas.create_text(
                (x1 + x2) / 2,
                white_height - 17,
                text=note_names[semitone % 12],
                fill=SUBTEXT_COLOR,
                font=("Arial", 8, "bold")
            )

            self.white_keys.append({
                "note": semitone,
                "x1": x1,
                "x2": x2,
                "y1": 5,
                "y2": white_height,
                "id": key_id
            })

        # Menggambar 15 tuts hitam
        for octave in range(3):
            for note in black_notes:
                semitone = octave * 12 + note

                previous_white = sum(
                    1 for n in range(semitone)
                    if n % 12 in white_notes
                )

                x1 = (
                    start_x
                    + previous_white * white_width
                    - black_width / 2
                )
                x2 = x1 + black_width

                key_id = self.rounded_rectangle(
                    canvas,
                    x1, 5,
                    x2, black_height,
                    6, BLACK_KEY_COLOR, BROWN_COLOR
                )

                self.black_keys.append({
                    "note": semitone,
                    "x1": x1,
                    "x2": x2,
                    "y1": 5,
                    "y2": black_height,
                    "id": key_id
                })
 
#memainkan note nadanya
    def play_note(self, semitone):
        if not self.audio_ready:
            self.status.config(text="Audio unavailable")
            return

        # Menentukan nama nada
        note_name = NOTE_NAMES[semitone % 12]
        octave = 4 + semitone // 12

        filename = (
            f"INSPiano_Vel03_"
            f"{note_name.replace('#', 's')}"
            f"{octave}_01.ogg"
        )

        sample_path = ASSET_DIR / filename

        # Memeriksa file audio
        if not sample_path.exists():
            self.status.config(
                text=f"Sound file not found: {filename}"
            )
            return

        try:
            # Memuat suara jika belum pernah digunakan
            if semitone not in self.sounds:
                self.sounds[semitone] = pygame.mixer.Sound(
                    str(sample_path)
                )

            # Memainkan suara
            self.sounds[semitone].play()

            self.status.config(
                text=f"♫ Playing note: {note_name}{octave}"
            )

        except pygame.error as error:
            self.status.config(text="Cannot play audio")
            print("Audio error:", error)


    #pencet tuts
    def on_piano_click(self, event):
        # Periksa tombol hitam terlebih dahulu
        for key in self.black_keys:
            if (
                key["x1"] <= event.x <= key["x2"]
                and key["y1"] <= event.y <= key["y2"]
            ):
                self.play_note(key["note"])
                self.piano_canvas.itemconfig(
                    key["id"],
                    fill=MOCHA_COLOR
                )
                self.root.after(
                    120,
                    lambda k=key: self.piano_canvas.itemconfig(
                        k["id"], fill=BLACK_KEY_COLOR
                    )
                )
                return

        # Periksa tombol putih
        for key in self.white_keys:
            if (
                key["x1"] <= event.x <= key["x2"]
                and key["y1"] <= event.y <= key["y2"]
            ):
                self.play_note(key["note"])
                self.piano_canvas.itemconfig(
                    key["id"],
                    fill=PRESSED_COLOR
                )
                self.root.after(
                    120,
                    lambda k=key: self.piano_canvas.itemconfig(
                        k["id"], fill=WHITE_KEY_COLOR
                    )
                )
                return


    #bagia bawah
    def create_footer(self):
        tk.Label(
            self.root,
            text="KEYNOTE  •  Created with Python",
            font=("Arial", 9),
            fg=SUBTEXT_COLOR,
            bg=BG_COLOR
        ).pack(pady=10)

    
if __name__ == "__main__":
    root = tk.Tk()
    app = KeynoteApp(root)
    root.mainloop()

import tkinter as tk
from tkinter import ttk

# Warna aplikasi
BG_COLOR = "#151923"
PANEL_COLOR = "#202838"
ACCENT_COLOR = "#65B9E8"
TEXT_COLOR = "#FFFFFF"
SUBTEXT_COLOR = "#AAB5C5"


class KeynoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("KEYNOTE - Virtual Piano")
        self.root.geometry("1000x650")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        self.create_header()
        self.create_main_content()
        self.create_footer()

    def create_header(self):
        header = tk.Frame(self.root, bg=BG_COLOR)
        header.pack(fill="x", padx=35, pady=(25, 15))

        title = tk.Label(
            header,
            text="KEYNOTE",
            font=("Arial", 28, "bold"),
            fg=ACCENT_COLOR,
            bg=BG_COLOR
        )
        title.pack(anchor="w")

        subtitle = tk.Label(
            header,
            text="Virtual Piano & Music Composer",
            font=("Arial", 11),
            fg=SUBTEXT_COLOR,
            bg=BG_COLOR
        )
        subtitle.pack(anchor="w")

    def create_main_content(self):
        main = tk.Frame(
            self.root,
            bg=PANEL_COLOR,
            padx=25,
            pady=25
        )
        main.pack(fill="both", expand=True, padx=35, pady=10)

        heading = tk.Label(
            main,
            text="VIRTUAL PIANO",
            font=("Arial", 18, "bold"),
            fg=TEXT_COLOR,
            bg=PANEL_COLOR
        )
        heading.pack(anchor="w")

        description = tk.Label(
            main,
            text="Play notes and create your own melody.",
            font=("Arial", 10),
            fg=SUBTEXT_COLOR,
            bg=PANEL_COLOR
        )
        description.pack(anchor="w", pady=(5, 25))

        piano_area = tk.Frame(
            main,
            bg="#303B4D",
            height=250
        )
        piano_area.pack(fill="x", pady=10)
        piano_area.pack_propagate(False)

        piano_label = tk.Label(
            piano_area,
            text="Your virtual piano will appear here.",
            font=("Arial", 12),
            fg=SUBTEXT_COLOR,
            bg="#303B4D"
        )
        piano_label.pack(expand=True)

    def create_footer(self):
        footer = tk.Label(
            self.root,
            text="KEYNOTE | Created with Python",
            font=("Arial", 9),
            fg=SUBTEXT_COLOR,
            bg=BG_COLOR
        )
        footer.pack(pady=15)


# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = KeynoteApp(root)
    root.mainloop()

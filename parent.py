
import tkinter as tk

# Warna aplikasi
BG = "#F4EBDD"
PANEL = "#FFFDF8"
MOCHA = "#A78365"
BROWN = "#594536"
SUBTEXT = "#94785F"
WHITE_KEY = "#FAF6EE"
PRESSED = "#D9BFA5"


class AplikasiDasar:
    def __init__(self, root):
        self.root = root
        self.root.title("KEYNOTE - Virtual Piano")
        self.root.geometry("1000x650")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)
